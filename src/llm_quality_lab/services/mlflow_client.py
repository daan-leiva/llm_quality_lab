import os

import mlflow


def get_mlflow_tracking_uri() -> str:
    uri = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000")
    return uri

def configuration_mlflow() -> None:
    uri = get_mlflow_tracking_uri()
    mlflow.set_tracking_uri(uri)