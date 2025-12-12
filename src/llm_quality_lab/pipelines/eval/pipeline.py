from zenml import pipeline

from llm_quality_lab.pipelines.eval.steps.call_llm_api_step import call_llm_api
from llm_quality_lab.pipelines.eval.steps.compute_drift_step import compute_drift
from llm_quality_lab.pipelines.eval.steps.export_prometheus_metrics_step import (
    export_metrics,
)
from llm_quality_lab.pipelines.eval.steps.llm_judge_step import judge_batch
from llm_quality_lab.pipelines.eval.steps.load_recent_requests_step import (
    load_recent_requests,
)
from llm_quality_lab.pipelines.eval.steps.log_to_mlflow_step import log_batch


@pipeline(enable_cache=False)
def llm_eval_pipeline():
    prompts = load_recent_requests()
    api_results = call_llm_api(prompts)
    drift_score = compute_drift(prompts)
    quality_score = judge_batch(api_results)
    log_batch(api_results, drift_score, quality_score)
    export_metrics(api_results, drift_score, quality_score)