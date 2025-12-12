# LLM Response Drift and Quality Monitoring

This repo is a small, production style LLM monitoring lab. It serves an inference API, logs real traffic, runs repeatable evaluations with ZenML, tracks experiments in MLflow, and exports drift and quality metrics to Prometheus and Grafana.

The goal is to detect when the prompts users ask are changing and when the model responses are getting worse, then make that visible in a dashboard and usable for alerts or retraining.

## Overview

The system is an end to end evaluation and monitoring loop built with **ZenML**, **MLflow**, **Prometheus**, and **Grafana**.

**What it measures**
- **Input drift**: semantic change in recent prompts compared to a rolling reference window
- **Output quality**: a judge score from OpenAI (optional) or a local heuristic fallback
- **Serving metrics**: request count, latency, and token usage from the API

**Repository layout**
- `src/llm_quality_lab/app/` - FastAPI inference service, metrics, settings
- `src/llm_quality_lab/pipelines/` - ZenML pipelines (ingest, eval, retrain)
- `infra/` - docker compose resources for Prometheus, Pushgateway, Grafana, MLflow
- `.data/` - runtime data (logged prompts, rolling drift reference)

## Core workflow

1) **Inference and logging**
- A FastAPI service exposes `POST /generate`.
- Each request is appended to `.data/requests.jsonl` with a timestamp so the evaluation pipeline can re score real traffic later.
- The service exposes Prometheus metrics at `/metrics`.

2) **Evaluation pipeline (ZenML)**
- Loads the most recent N prompts from `.data/requests.jsonl`.
- Calls the same inference API to get fresh responses for those prompts.
- Computes semantic input drift by embedding current prompts and comparing to a rolling reference.
- Scores output quality using either:
  - OpenAI (when `LLM_JUDGE_PROVIDER=openai` and an API key is provided), or
  - a built in heuristic fallback.
- Logs metrics and parameters to MLflow.

3) **Metric export**
- The evaluation pipeline pushes its batch metrics to **Prometheus Pushgateway**.
- Prometheus scrapes both the API and Pushgateway.
- Grafana visualizes the time series.

**Example metrics**
- `llm_quality_score`
- `llm_input_drift_score`
- `llm_eval_batch_size`
- API latency and request counters

4) **Planned retrain and refresh**
- When drift exceeds a threshold, a retrain pipeline can fine tune a small domain model on recent prompts and register a new version in MLflow.
- The inference service can be updated to load that version.

## Why this project matters

- Demonstrates an end to end MLOps pattern for LLM systems: serving, logging, evaluation, drift detection, experiment tracking, and monitoring.
- Evaluates on real prompts captured from the API instead of a static offline test set.
- Implements an LLM as judge option while still supporting local judging for reproducibility and cost control.

## Compatible stack

| Component | Version |
|------------|----------|
| Python | 3.10.x |
| ZenML | 0.91.0 |
| Pydantic | 2.7.4 |
| Pydantic-Settings | 2.2.1 |
| SQLModel | 0.0.18 |
| SQLAlchemy | 2.0.31 |

## Project setup

```bash
# 1. Clone the repo
git clone git@github.com:daan-leiva/llm_quality_lab.git
cd llm_quality_lab

# 2. Install dependencies (editable)
pip install -e .

# 3. Initialize ZenML (resets local store if needed)
bash clean_zenml.sh

# 4. Start the monitoring stack (Prometheus, Pushgateway, Grafana, MLflow)
docker compose up -d

# 5. Run the API locally (if not running in Docker)
uvicorn llm_quality_lab.app.main:app --reload
```

## Environment variables

Create a `.env` file for secrets and configuration (do not commit it). Users should supply their own keys.

```bash
LLM_DEFAULT_MODEL=manufacturing-qa-v0
LLM_JUDGE_PROVIDER=openai
LLM_JUDGE_OPENAI_API_KEY=your_key_here
MLFLOW_TRACKING_URI=http://localhost:5000
PUSHGATEWAY_HOST=localhost:9091  # use pushgateway:9091 when running inside Docker
```

Recommended: add `.env` to `.gitignore`.

## Usage

### 1) Send a request to the LLM API

```bash
curl -X POST http://localhost:8000/generate   -H "Content-Type: application/json"   -d '{"prompt": "Explain what a drift detector does in ML"}'
```

### 2) Run the evaluation pipeline

```bash
python run_eval_pipeline.py
```

### 3) Open the dashboards

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- MLflow: http://localhost:5000

## Architecture

1. FastAPI service: serves the model, logs traffic, exposes `/metrics`
2. ZenML eval pipeline: batch job that scores drift and quality
3. Prometheus plus Pushgateway: metrics collection for both long lived services and short lived jobs
4. Grafana: dashboards
5. MLflow: experiment tracking and model lineage

## Roadmap

1. **Domain data generator**
   - Create a compact dataset of aerospace and manufacturing style Q&A examples for demos and regression tests.

2. **Small local model integration**
   - Replace the rule based generator with a small Hugging Face instruct model optimized for CPU inference.
   - Add a loader in `app/models.py` that can switch between a local model, a remote OpenAI endpoint, and the demo generator.

3. **Retraining pipeline**
   - Extend ZenML to load new prompt response pairs from `.data/requests.jsonl`, fine tune a local model (LoRA), and register it in MLflow.
   - Optionally write a current model pointer that the API can read at startup.

4. **Alerting and thresholds**
   - Define thresholds for drift and quality scores.
   - Trigger notifications or retraining when metrics cross thresholds.

5. **Deployment**
   - Containerize and deploy the FastAPI service.
   - Keep Prometheus and Grafana as optional local components, or deploy them when needed for the demo.

6. **Better judge**
   - Add structured evaluation prompts that score correctness, domain relevance, and completeness.
   - Log judge traces to MLflow for review and auditability.
