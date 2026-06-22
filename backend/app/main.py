from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.assistant_routes import router
from app.core.config import CORS_ORIGINS, PDF_PATH, validate_settings
from app.nlp.faiss_vector_store import FaissVectorStore


validate_settings()
app = FastAPI(title="Document RAG Assistant API", version="2.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)
app.include_router(router, prefix="/api")


@app.get("/health", tags=["system"])
def health():
    index_ready = FaissVectorStore().is_compatible()
    return {
        "status": "ready" if PDF_PATH.is_file() and index_ready else "setup_required",
        "pdf_ready": PDF_PATH.is_file(),
        "index_ready": index_ready,
    }
