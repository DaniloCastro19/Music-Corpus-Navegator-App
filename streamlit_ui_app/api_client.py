import requests
from config import API_BASE, TIMEOUT
from typing import Any, Dict, List


def ingest_document(file_bytes: bytes, filename: str) -> str:
    files = {"file": (filename, file_bytes)}

    response = requests.post(f"{API_BASE}/api/ingest", files=files)
    response.raise_for_status()
    return response.json()["doc_id"]


def search_coincidences(query: str, n_results: int) -> List[Dict[str, Any]]:
    response = requests.post(
        f"{API_BASE}/api/query", json={"query": query, "n_result": n_results}
    )
    response.raise_for_status()
    return response.json()


def get_clusters(
    perplexity: float, tsne_components: int, k_min: int = 2, k_max: int = 10
) -> Dict[str, Any]:
    params = {
        "perplexity": perplexity,
        "n_components": tsne_components,
        "k_min": k_min,
        "k_max": k_max,
    }

    response = requests.get(f"{API_BASE}/api/cluster", params=params, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def get_anomalies(
    n_estimators: int = 100, contamination: float = 0.05
) -> List[Dict[str, Any]]:
    params = {
        "n_estimators": n_estimators,
        "contamination": contamination,
    }

    response = requests.get(f"{API_BASE}/api/anomalies", params=params, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()
