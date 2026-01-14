import numpy as np
from sentence_transformers import SentenceTransformer

from core.embedding_model.embedding_engine import EmbeddingEngine

from core.preprocessing.document_processor import chunk_text


DEFAULT_EMB_MODEL = "all-MiniLM-L6-v2"


# Embedding Model Concrete implementation for Sentence Transfomer Models
class SentenceTransformerEmbeddingModel(EmbeddingEngine):
    def __init__(self, model_name: str = DEFAULT_EMB_MODEL):

        super().__init__(SentenceTransformer(model_name))

    def generate_embbeding(self, docs: list[str]) -> list[list[float]]:
        embeddings = self.model.encode(docs)
        return [
            emb.tolist() if hasattr(emb, "tolist") else list(emb) for emb in embeddings
        ]

    def process_large_doc(self, text: str, chunk_size: int = 256) -> np.ndarray:

        chunks = chunk_text(text, chunk_size)

        embeddings = self.generate_embbeding(chunks)

        if len(embeddings) == 1:
            return embeddings[0]

        avg = np.mean(np.array(embeddings), axis=0)
        return avg.tolist()
