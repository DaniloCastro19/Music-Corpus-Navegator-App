from chromadb import Documents, Embeddings
import numpy as np
from core.embedding_model.embedding_engine import EmbeddingEngine


class EmbeddingModelService:

    def __init__(self, embedding_engine: EmbeddingEngine):
        self.embedding_engine = embedding_engine

    def generate_embbeding(self, docs: list[str]) -> list[list[float]]:
        return self.embedding_engine.generate_embbeding(docs)

    def process_large_doc(self, text: str, chunk_size: int = 256) -> np.ndarray:
        return self.embedding_engine.process_large_doc(text, chunk_size)
