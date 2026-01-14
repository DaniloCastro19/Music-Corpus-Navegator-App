from pydantic import BaseModel, Field
from typing import List
from uuid import UUID


class AnomalyResponse(BaseModel):
    id: UUID = Field(..., description="Unique document identifier")
    anomaly: bool = Field(..., description="True for anomaly, False if is normal")
    score: float = Field(..., description="Anomaly score (lower => more anomaly)")


class AnomalyRequest(BaseModel):
    n_estimators: int = 100
    contamination: float = 0.05
    random_state: int = 42


class ClusterResponse(BaseModel):
    ids: List[UUID]
    tsne: List[List[float]]
    labels: List[int]
    sources: List[str]


class QueryRequest(BaseModel):
    query: str
    n_result: int = 5
