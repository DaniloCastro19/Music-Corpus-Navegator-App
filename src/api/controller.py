from fastapi import APIRouter, HTTPException, UploadFile, File, Query
from api.dependencies import document_service
from api.dependencies import analysis_service
from typing import List, Dict, Any
from api.schemas import QueryRequest, AnomalyResponse, ClusterResponse

router = APIRouter()


@router.post("/ingest")
async def ingest_document(file: UploadFile = File(...)):

    try:
        file_bytes = await file.read()
        result = document_service.ingest_document(file_bytes, file.filename)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/query", response_model=List[Dict[str, Any]])
def query_documents(req: QueryRequest):

    try:
        results = document_service.query_documents(
            query_text=req.query, n_results=req.n_result
        )

        return results

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/anomalies",
    response_model=List[AnomalyResponse],
    summary="Retrieve all anomalies score",
)
def get_anomalies(
    n_estimators: int = Query(100, ge=1, le=100, description="Number of trees"),
    contamination: float = Query(
        0.05, ge=0.0, lt=0.5, description="Expected anomalies fraction"
    ),
    random_state: int = Query(42, ge=0, description="Random seed"),
):

    try:
        return analysis_service.detect_anomalies(
            n_estimators=n_estimators,
            contamination=contamination,
            random_state=random_state,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/cluster",
    response_model=ClusterResponse,
    summary="TSNE+ KMeans aver all embeddings",
)
def clusters(
    perplexity: float = Query(30.0, ge=5.0, le=50.0, description="Perplexity for TSNE"),
    n_components: int = Query(2, ge=2, le=3, description="Out dimensions of TSNE"),
    k_min: int = Query(2, ge=2, le=10, description="Min number of clusters to try"),
    k_max: int = Query(10, ge=2, le=20, description="Max number of clusters to try"),
):
    """
    Retrieve all embeddings of BD, applies TSNE and then KMEANS.
    returns:
    - IDs,
    - reduced coordinates,
    - cluster labels,
    - file names,
    - number of selected clusters,
    - optimum cluster score
    """

    try:
        result = analysis_service.clustering(
            perplexity=perplexity, n_components=n_components, k_min=k_min, k_max=k_max
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
