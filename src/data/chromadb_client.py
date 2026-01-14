from typing import Any, Dict, Optional, Union, List
import uuid
import chromadb
import numpy as np


class ChromaClient:

    def __init__(self, host: str, port: int = 8000):

        self.host = host
        self.port = port
        self.client = chromadb.HttpClient(host=host, port=port)
        print(self.client.heartbeat(), "-> DB Alive!")

    def create_collection(self, colletion_name: str):
        collection = self.client.get_or_create_collection(name=colletion_name)

        return collection

    def insert_data(
        self,
        collection: chromadb.Collection,
        ids: List[str],
        embeddings: list[list[float]],
        metadatas: list[dict],
        documents: list[Optional[str]],
    ) -> None:

        n = len(ids)

        assert len(embeddings) == n and len(metadatas) == n and len(documents) == n

        collection.add(
            ids=ids,
            embeddings=embeddings,
            metadatas=metadatas,
            documents=documents,
        )

    def delete_collection(self, collection_name: str):
        self.client.delete_collection(name=collection_name)
        print(f"Collection: {collection_name} deleted")

    def search_similarities(
        self, collection, query_embedding: list[float], n_results: int = 5
    ) -> list[dict]:
        """
        executes a semantic query in the collection
        return the dicts, distance, document and metadata
        """
        raw = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=["distances", "metadatas"],
        )

        ids = raw["ids"][0]
        distances = raw["distances"][0]
        metadatas = raw["metadatas"][0]

        results = []

        for _id, dist, meta in zip(ids, distances, metadatas):
            results.append({"id": _id, "distance": dist, "metadata": meta})

        return results
