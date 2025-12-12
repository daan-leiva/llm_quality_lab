from zenml import pipeline

from llm_quality_lab.pipelines.retrain.steps.prepare_data_step import prepare_data
from llm_quality_lab.pipelines.retrain.steps.register_model_step import register_model
from llm_quality_lab.pipelines.retrain.steps.train_adapter_step import train_adapter


@pipeline(enable_cache=False)
def retrain_pipeline():
    samples = prepare_data()
    model_path = train_adapter(samples)
    register_model(model_path)