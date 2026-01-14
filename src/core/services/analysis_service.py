import numpy as np
from core.analysis.clustering import run_t_sne, run_k_means
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from typing import List, Dict, Any


class AnalysisService:
    def __init__(self, db_client, collection):
        self.db_client = db_client
        self.collection = collection

    def fetch_all_embeddings(self) -> tuple[list[str], np.array]:
        """
        Retrieve all embeddings and ids from ChromaDB
        """
        raw = self.collection.get(include=["embeddings", "metadatas"])

        ids = raw["ids"]

        emb_lists = raw["embeddings"]

        metadatas = raw["metadatas"]

        return ids, np.array(emb_lists), metadatas

    def scale_with_standard(self, embeddings: np.array):

        scaler = StandardScaler()
        return scaler.fit_transform(embeddings)

    def clustering(
        self,
        perplexity: float = 30.0,
        n_components: int = 2,
        k_min: int = 2,
        k_max: int = 10,
    ) -> dict:
        ids, embeddings, metas = self.fetch_all_embeddings()
        scaled_emb = self.scale_with_standard(embeddings)

        x_t_sne = run_t_sne(
            scaled_emb, n_components=n_components, perplexity=perplexity
        )
        best_k = k_min
        best_score = -1
        best_labels = []

        for k in range(k_min, min(k_max, len(x_t_sne)) + 1):
            labels = run_k_means(x_t_sne, n_clusters=k)
            if len(set(labels)) == 1:
                continue

            score = silhouette_score(x_t_sne, labels)

            if score > best_score:
                best_score = score
                best_k = k
                best_labels = labels

        return {
            "ids": ids,
            "tsne": x_t_sne.tolist(),
            "labels": best_labels.tolist(),
            "sources": [met.get("source") for met in metas],
            "n_clusters": best_k,
            "silhouette_Score": best_score,
        }

    def detect_anomalies(
        self,
        n_estimators: int = 100,
        contamination: float = 0.05,
        random_state: int = 42,
    ) -> List[Dict[str, Any]]:
        """
        - Retrieve IDs and embeddings.
        - Set Isolation Forest.
        - Generate labels (-1 = anomaly, 1 = normal) and scores.
        - Return a list of dicts with id, score and flag of anomalies.
        """

        ids, embeddings, metadatas = self.fetch_all_embeddings()
        scaled_emb = self.scale_with_standard(embeddings)

        model = IsolationForest(
            n_estimators=n_estimators,
            contamination=contamination,
            random_state=random_state,
        )
        model.fit(scaled_emb)
        labels = model.predict(scaled_emb)
        scores = model.decision_function(scaled_emb)

        return [
            {"id": _id, "anomaly": (lbl == -1), "score": float(sc)}
            for _id, lbl, sc in zip(ids, labels, scores)
        ]
