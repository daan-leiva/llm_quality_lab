from __future__ import annotations

from pathlib import Path

import numpy as np

BASE_DIR = Path(".data")
BASE_DIR.mkdir(exist_ok=True, parents=True)


def save_reference_embeddings(arr: np.ndarray, path: str = "reference_embeddings.npy") -> None:
    np.save(BASE_DIR / path, arr)

def load_reference_embeddings(path: str = "reference_embeddings.npy") -> np.ndarray | None:
    f = BASE_DIR / path
    if not f.exists():
        return None
    return np.load(f)