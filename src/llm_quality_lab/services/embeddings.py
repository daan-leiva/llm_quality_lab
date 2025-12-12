from __future__ import annotations

from typing import List

import numpy as np

try:
    from sentence_transformers import SentenceTransformer
    _HAS_ST = True
except Exception as _:
    _HAS_ST = False

class EmbeddingService:
    def __init__(self, model_name: str = 'sentence-transformers/all-MiniLM-L6-v2'):
        self.model_name = model_name
        self.model = None
        if _HAS_ST:
            self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> np.ndarray:
        if self.model is None:
            # fallback for environments without sentence transformers
            return np.random.normal(size=(len(texts), 384)).astype("float32")
        return np.array(self.model.encode(texts, convert_to_numpy=True))
    
# simple singleton
_embedding_service = None

def get_embedding_service() -> EmbeddingService:
    global _embedding_service
    if _embedding_service is None:
        _embedding_service = EmbeddingService()
    return _embedding_service