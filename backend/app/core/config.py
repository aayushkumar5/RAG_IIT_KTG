import os
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_DIR = BACKEND_DIR.parent
DATA_DIR = Path(os.getenv("DATA_DIR", str(BACKEND_DIR / "data"))).resolve()

API_HOST = os.getenv("API_HOST", "127.0.0.1")
API_PORT = int(os.getenv("API_PORT", "8000"))
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    ).split(",")
    if origin.strip()
]

DEFAULT_MODEL_TYPE = os.getenv("DEFAULT_MODEL_TYPE", "ollama")
DEFAULT_OLLAMA_MODEL = os.getenv("DEFAULT_OLLAMA_MODEL", "gemma3")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
OLLAMA_TIMEOUT_SECONDS = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "60"))

EMBEDDING_MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL_NAME",
    "sentence-transformers/all-MiniLM-L6-v2",
)
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "120"))
TOP_K_RETRIEVAL = int(os.getenv("TOP_K_RETRIEVAL", "5"))
MIN_RELEVANCE_SCORE = float(os.getenv("MIN_RELEVANCE_SCORE", "0.25"))

PDF_PATH = Path(
    os.getenv("PDF_PATH", str(DATA_DIR / "Annual-Report-2024-25.pdf"))
).resolve()
VECTOR_STORE_PATH = Path(
    os.getenv("VECTOR_STORE_PATH", str(DATA_DIR / "faiss_index"))
).resolve()


def validate_settings():
    if DEFAULT_MODEL_TYPE not in {"ollama", "extractive"}:
        raise ValueError("DEFAULT_MODEL_TYPE must be 'ollama' or 'extractive'.")
    if CHUNK_SIZE < 100:
        raise ValueError("CHUNK_SIZE must be at least 100 characters.")
    if not 0 <= CHUNK_OVERLAP < CHUNK_SIZE:
        raise ValueError("CHUNK_OVERLAP must be non-negative and smaller than CHUNK_SIZE.")
    if TOP_K_RETRIEVAL < 1:
        raise ValueError("TOP_K_RETRIEVAL must be at least 1.")
    if not -1.0 <= MIN_RELEVANCE_SCORE <= 1.0:
        raise ValueError("MIN_RELEVANCE_SCORE must be between -1 and 1.")
