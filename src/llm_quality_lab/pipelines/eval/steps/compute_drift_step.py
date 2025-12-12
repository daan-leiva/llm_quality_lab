from pathlib import Path

import numpy as np
from zenml import step

from llm_quality_lab.services.embeddings import get_embedding_service

DATA_DIR = Path(".data")
DATA_DIR.mkdir(exist_ok=True, parents=True)
REF_PATH = DATA_DIR / "reference_mean.py"


@step
def compute_drift(prompts: list[str], alpha: float = 0.2) -> float:
    """
    Compute drfit of current batch against a rolling reference.
    Reference is udpated as
    new_ref = alpha * current_mean + (1 - alpha) * old_ref
    """
    emb_svc = get_embedding_service()
    current_embs = emb_svc.embed(prompts) # shape (N, D)
    current_mean = current_embs.mean(axis=0)

    if not REF_PATH.exists():
        np.save(REF_PATH, current_mean)
        return 0.0
    
    ref_mean = np.load(REF_PATH)
    # L2 distance between means
    drift = float(np.linalg.norm(current_mean - ref_mean))

    updated_ref = alpha * current_mean + (1.0 - alpha) * ref_mean
    np.save(REF_PATH, updated_ref)


    return drift