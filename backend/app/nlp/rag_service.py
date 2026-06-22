from functools import lru_cache

from app.core.config import (
    DEFAULT_OLLAMA_MODEL,
    MIN_RELEVANCE_SCORE,
    TOP_K_RETRIEVAL,
)
from app.nlp.faiss_vector_store import FaissVectorStore
from app.nlp.ollama_generator import generate_with_ollama
from app.nlp.semantic_retriever import SemanticRetriever
from app.nlp.sentence_embedder import SentenceEmbedder


@lru_cache(maxsize=1)
def get_retrieval_pipeline():
    embedder = SentenceEmbedder()
    vector_store = FaissVectorStore(embedding_model=embedder.model_name)
    vector_store.load()
    return embedder, SemanticRetriever(vector_store, MIN_RELEVANCE_SCORE)


def answer_document_question(query, model_type="ollama", model_name=None):
    query = query.strip()
    if not query:
        raise ValueError("Query must not be empty.")

    embedder, retriever = get_retrieval_pipeline()
    results = retriever.retrieve(embedder.embed_text(query), TOP_K_RETRIEVAL)
    if not results:
        return {
            "response_type": "rag",
            "intent": "document_question",
            "answer": "I could not find sufficiently relevant information in the indexed document.",
            "sources": [],
            "generation_mode": "extractive",
        }

    sources = [
        {
            "page": chunk.get("metadata", {}).get("page"),
            "score": chunk["score"],
            "excerpt": " ".join(chunk["text"].split())[:240],
        }
        for chunk in results
    ]
    extractive_answer = "\n\n".join(
        f"[Page {source['page'] or '?'}] {source['excerpt']}"
        for source in sources[:3]
    )

    answer = extractive_answer
    generation_mode = "extractive"
    warning = None
    if model_type == "ollama":
        try:
            answer = generate_with_ollama(
                query,
                results,
                model_name or DEFAULT_OLLAMA_MODEL,
            )
            generation_mode = "ollama"
        except RuntimeError as error:
            warning = f"{error} Showing retrieved passages instead."

    return {
        "response_type": "rag",
        "intent": "document_question",
        "answer": answer,
        "sources": sources,
        "generation_mode": generation_mode,
        "warning": warning,
    }
