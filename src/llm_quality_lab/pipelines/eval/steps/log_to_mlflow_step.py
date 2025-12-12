import mlflow
from zenml import step

from llm_quality_lab.app.judge_settings import judge_settings


@step
def log_batch(results: list[dict], drift_score: float, quality_score: float) -> None:
    with mlflow.start_run(run_name="llm_eval_batch"):
        latencies = [r["latency_ms"] for r in results]
        tokens_in = [r["tokens_in"] for r in results]
        tokens_out = [r["tokens_out"] for r in results]

        mlflow.log_metric("batch_size", len(results))
        mlflow.log_metric("latency_ms_avg", sum(latencies) / len(latencies))
        mlflow.log_metric("tokens_in_total", sum(tokens_in))
        mlflow.log_metric("tokens_out_total", sum(tokens_out))

        # new 
        mlflow.log_metric("drift_score", drift_score)
        mlflow.log_metric("quality_score", quality_score)

        mlflow.log_param("models_in_bach", list({r["model"] for r in results}))
        mlflow.log_param("judge_provider", judge_settings.judge_provider)