import json
from pathlib import Path

import faiss
import numpy as np

from app.core.config import EMBEDDING_MODEL_NAME, VECTOR_STORE_PATH


INDEX_FORMAT_VERSION = 2


class FaissVectorStore:
    def __init__(self, path=VECTOR_STORE_PATH, embedding_model=EMBEDDING_MODEL_NAME):
        self.path = Path(path)
        self.embedding_model = embedding_model
        self.index_file = self.path / "index.faiss"
        self.metadata_file = self.path / "metadata.json"
        self.index = None
        self.chunks = []

    def is_compatible(self):
        if not self.index_file.is_file() or not self.metadata_file.is_file():
            return False
        try:
            payload = json.loads(self.metadata_file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return False
        return (
            payload.get("format_version") == INDEX_FORMAT_VERSION
            and payload.get("embedding_model") == self.embedding_model
            and isinstance(payload.get("dimension"), int)
            and isinstance(payload.get("chunks"), list)
        )

    def build(self, chunks):
        if not chunks:
            raise ValueError("Cannot build a vector index without chunks.")

        vectors = np.asarray([chunk["embedding"] for chunk in chunks], dtype="float32")
        if vectors.ndim != 2 or vectors.shape[1] == 0:
            raise ValueError("Chunk embeddings must be a non-empty two-dimensional matrix.")
        faiss.normalize_L2(vectors)

        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)
        self.chunks = [
            {"text": chunk["text"], "metadata": dict(chunk.get("metadata", {}))}
            for chunk in chunks
        ]

        self.path.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(self.index_file))
        payload = {
            "format_version": INDEX_FORMAT_VERSION,
            "embedding_model": self.embedding_model,
            "dimension": vectors.shape[1],
            "chunks": self.chunks,
        }
        self.metadata_file.write_text(
            json.dumps(payload, ensure_ascii=True),
            encoding="utf-8",
        )

    def load(self):
        if not self.index_file.is_file() or not self.metadata_file.is_file():
            raise FileNotFoundError(
                f"Compatible FAISS index not found at {self.path}. "
                "Run build_faiss_index.py from the project root."
            )

        payload = json.loads(self.metadata_file.read_text(encoding="utf-8"))
        if payload.get("format_version") != INDEX_FORMAT_VERSION:
            raise ValueError("FAISS metadata format is outdated; rebuild the index.")
        if payload.get("embedding_model") != self.embedding_model:
            raise ValueError(
                "FAISS index was built with a different embedding model; rebuild the index."
            )

        self.index = faiss.read_index(str(self.index_file))
        self.chunks = payload.get("chunks", [])
        if self.index.metric_type != faiss.METRIC_INNER_PRODUCT:
            raise ValueError("FAISS index uses the wrong similarity metric; rebuild it.")
        if self.index.d != payload.get("dimension"):
            raise ValueError("FAISS index dimension does not match its metadata.")
        if self.index.ntotal != len(self.chunks):
            raise ValueError("FAISS index and chunk metadata have different item counts.")

    def search(self, query_embedding, top_k=5, minimum_score=-1.0):
        if self.index is None:
            raise RuntimeError("FAISS index is not loaded.")
        if top_k < 1 or self.index.ntotal == 0:
            return []

        query = np.asarray(query_embedding, dtype="float32").reshape(1, -1)
        if query.shape[1] != self.index.d:
            raise ValueError(
                f"Query embedding has {query.shape[1]} dimensions; expected {self.index.d}."
            )
        faiss.normalize_L2(query)
        scores, indices = self.index.search(query, min(top_k, self.index.ntotal))

        results = []
        for score, index in zip(scores[0], indices[0]):
            if 0 <= index < len(self.chunks) and float(score) >= minimum_score:
                result = dict(self.chunks[index])
                result["score"] = float(score)
                results.append(result)
        return results
