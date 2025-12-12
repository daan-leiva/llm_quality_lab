import json
from pathlib import Path
from typing import Any, Dict, List

from zenml import step


@step
def prepare_data(corpus_path: str = "data/manufacturing_qa.jsonl", requests_path: str = ".data/requests.jsonl", limit_requests: int = 50) -> List[Dict[str, Any]]:
    samples: List[Dict[str, Any]] = []

    cpath = Path(corpus_path)
    if cpath.exists():
        with cpath.open() as f:
            for line in f:
                samples.append(json.loads(line))

    rpath = Path(requests_path)
    if rpath.exists():
        tmp: List[Dict[str, Any]] = []
        with rpath.open() as f:
            for line in f:
                obj = json.loads(line)
                tmp.append(
                    {
                        "question": obj["prompt"],
                        "answer": "PLACEHOLDER. This came from a logged user prompt.",
                        "source": "logged_request",
                    }
                )
        samples.extend(tmp[-limit_requests:])

    return samples