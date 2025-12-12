from pathlib import Path

import mlflow
from zenml import step


@step
def register_model(model_path: str) -> None:
    """
    Log the produced model directory to MLflow.
    This will show up under the default experiment unless you set MLFLOW_EXPERIMENT_NAME.
    """
    model_dir = Path(model_path)
    with mlflow.start_run(run_name="manufacturing_qa_retrain"):
        mlflow.log_param("source", "retrain_pipeline")
        mlflow.log_param("model_path", str(model_dir))
        if model_dir.exists():
            # log the whole directory
            mlflow.log_artifacts(str(model_dir))