from fastapi import FastAPI
from api.dependencies import document_service
from api.dependencies import LIBRARY_FOLDER
from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from api import controller


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        results = document_service.ingest_folder(LIBRARY_FOLDER)
        print(f"{len(results)} documents ingested!")
    except Exception as e:
        print(f"error processing {LIBRARY_FOLDER}: {e}")
    yield


app = FastAPI(title="Music Library API ", version="0.0.1", lifespan=lifespan)
app.include_router(controller.router, prefix="/api")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)
