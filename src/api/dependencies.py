import os
from data.chromadb_client import ChromaClient
from core.embedding_model.embedding_service import EmbeddingModelService
from core.services.analysis_service import AnalysisService
from core.embedding_model.sentence_transformer_engine import (
    SentenceTransformerEmbeddingModel,
)
from core.services.document_service import DocumentService

DB_HOST = os.getenv("DB_HOST")
LIBRARY_FOLDER = os.getenv("DOCUMENT_FOLDER", "src/music-library")

db_client = ChromaClient(host=DB_HOST)
EMB_MODEL = SentenceTransformerEmbeddingModel()

collection = db_client.create_collection("music-library")

document_service = DocumentService(db_client, collection, EMB_MODEL)
analysis_service = AnalysisService(db_client=db_client, collection=collection)
