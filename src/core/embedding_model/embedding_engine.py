from abc import ABC, abstractmethod
from chromadb import Documents, Embeddings
import numpy as np


# Abstrac class for Embbeding Model implementation
class EmbeddingEngine(ABC):

    def __init__(self, model):
        self.model = model

    @abstractmethod
    def generate_embbeding(self, docs: list[str]) -> list[list[float]]:
        pass

    @abstractmethod
    def process_large_doc(self, text: str, chunk_size: int = 256) -> np.ndarray:
        pass
