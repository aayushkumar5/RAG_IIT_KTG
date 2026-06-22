from sentence_transformers import SentenceTransformer

from app.core.config import EMBEDDING_MODEL_NAME


class SentenceEmbedder:
    def __init__(self, model_name=EMBEDDING_MODEL_NAME, local_files_only=True):
        self.model_name = model_name
        self.model = SentenceTransformer(
            model_name,
            local_files_only=local_files_only,
        )

    @property
    def dimension(self):
        return self.model.get_sentence_embedding_dimension()

    def embed_text(self, text):
        if not text or not text.strip():
            raise ValueError("Cannot embed empty text.")
        return self.model.encode(
            text,
            normalize_embeddings=True,
            convert_to_numpy=True,
        ).astype("float32")

    def embed_texts(self, texts):
        if not texts:
            return []
        return self.model.encode(
            texts,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        ).astype("float32")

    def embed_chunks(self, chunks):
        vectors = self.embed_texts([chunk["text"] for chunk in chunks])
        return [
            {
                "text": chunk["text"],
                "metadata": dict(chunk.get("metadata", {})),
                "embedding": vector,
            }
            for chunk, vector in zip(chunks, vectors)
        ]
