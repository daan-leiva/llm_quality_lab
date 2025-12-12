from fastapi import APIRouter, Response
from prometheus_client import (
    REGISTRY,
    Counter,
    Gauge,
    Histogram,
    generate_latest,
)

router = APIRouter()

REQUEST_COUNT = Counter(
    "llm_request_total",
    "Total number of LLM generation requests",
    ["model", "status"]
)

REQUEST_LATENCY = Histogram(
    "llm_request_latency_seconds",
    "LLM request latency in seconds",
    ["model"]
)

TOKENS_IN = Counter(
    "llm_tokens_in_total",
    "Total tokens in to LLM",
    ["model"]
)

TOKENS_OUT = Counter(
    "llm_tokens_out_total",
    "Total tokens out from LLM",
    ["model"]
)

# Pipeline level metrics
DRIFT_SCORE = Gauge(
    "llm_input_drift_score",
    "Drift score for recent prompts",
)

QUALITY_SCORE = Gauge(
    "llm_quality_score",
    "Average quality score from LLM judge",
)

BATCH_SIZE = Gauge(
    "llm_eval_batch_size",
    "Number of requets evaluated in the last batch"
)

@router.get("/metrics")
def metrics():
    data = generate_latest(REGISTRY)
    return Response(content=data, media_type="text/plain; version=0.0.4")