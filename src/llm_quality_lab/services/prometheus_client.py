import os

from prometheus_client import CollectorRegistry, Gauge, push_to_gateway


def push_eval_metrics(drift_score: float, quality_score: float, batch_size:int) -> None:
    """
    Push a snapshot of evaluation metrics to a Prometheus Pushgateway. This is meant for short lived evaluation runs.
    """
    registry = CollectorRegistry()

    g_drift = Gauge("llm_input_drift_score", "Drift score for recent LLM requests", registry=registry)
    g_quality = Gauge("llm_quality_score", "Average judged quality for recent LLM responses", registry=registry)
    g_batch = Gauge("llm_eval_batch_size", "Number of requests evaluated in the last batc", registry=registry)

    g_drift.set(drift_score)
    g_quality.set(quality_score)
    g_batch.set(batch_size)

    pg_host = os.getenv("PUSHGATEWAY", "localhost:9091")

    push_to_gateway(pg_host, job="llm_eval_pipeline", registry=registry)