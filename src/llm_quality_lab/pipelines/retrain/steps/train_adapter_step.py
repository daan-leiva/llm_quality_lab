from pathlib import Path
from typing import Any, Dict, List

from zenml import step


@step
def train_adapter(samples: List[Dict[str, Any]]) -> str:
    """
    For now we just persist the samples under artifacts/ and return the directory as if it was a trained model."
    """
    out_dir = Path("artifacts") / "models" / "manufacturing_qa_v0"
    out_dir.mkdir(parents=True, exist_ok=True)

    # save training data for inspection
    (out_dir / "train_data.json").write_text("\n".join(str(s) for s in samples), encoding="utf-8")

    return str(out_dir)