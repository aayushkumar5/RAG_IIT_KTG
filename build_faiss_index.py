import sys
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parent / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import CHUNK_OVERLAP, CHUNK_SIZE, PDF_PATH, VECTOR_STORE_PATH
from app.nlp.faiss_vector_store import FaissVectorStore
from app.nlp.pdf_document_loader import PdfDocumentLoader
from app.nlp.sentence_embedder import SentenceEmbedder
from app.nlp.text_chunker import TextChunker


def main():
    documents = PdfDocumentLoader(PDF_PATH).load()
    chunks = TextChunker(CHUNK_SIZE, CHUNK_OVERLAP).chunk_documents(documents)
    if not chunks:
        raise ValueError("Document ingestion produced no chunks.")

    embedder = SentenceEmbedder(local_files_only=False)
    embedded_chunks = embedder.embed_chunks(chunks)
    FaissVectorStore(embedding_model=embedder.model_name).build(embedded_chunks)

    obsolete_pickle = VECTOR_STORE_PATH / "meta.pkl"
    if obsolete_pickle.exists():
        obsolete_pickle.unlink()
    print(
        f"Built cosine FAISS index with {len(chunks)} chunks from "
        f"{len(documents)} pages at {VECTOR_STORE_PATH}."
    )


if __name__ == "__main__":
    main()
