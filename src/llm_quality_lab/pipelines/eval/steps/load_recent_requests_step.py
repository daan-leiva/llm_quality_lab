import json
from pathlib import Path
from typing import List

from zenml import step


@step
def load_recent_requests(limit: int = 50) -> list[str]:
    path = Path(".data") / "requests.jsonl"
    if not path.exists():
        return [
            "Summarize the following text about the manufacturing defefect",
            "Explain what a drift detector does in ML",
        ]
    
    prompts: List[str] = []
    with path.open() as f:
        for line in f:
            obj = json.loads(line)
            prompts.append(obj["prompt"])

    return prompts[-limit:]