from zenml import step

from llm_quality_lab.app.metrics import BATCH_SIZE, DRIFT_SCORE, QUALITY_SCORE
from llm_quality_lab.services.prometheus_client import push_eval_metrics


@step
def export_metrics(api_results: list[dict], drift_score: float, quality_score: float) -> None:
    print("[export_metrics] drift:", drift_score)
    print("[export_metrics] quality:", quality_score)
    print("[export_metrics] batch size:", len(api_results))
    batch_size = len(api_results)
    BATCH_SIZE.set(batch_size)
    DRIFT_SCORE.set(drift_score)
    QUALITY_SCORE.set(quality_score)

    # push to pushgateway
    push_eval_metrics(
        drift_score=drift_score,
        quality_score=quality_score,
        batch_size=batch_size
    )

    print(f"[export_metrics] Pushed to Pushgateway: drift={drift_score}, quality={quality_score}, batch={batch_size}")