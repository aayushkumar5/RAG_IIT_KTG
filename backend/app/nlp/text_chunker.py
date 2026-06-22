import re


class TextChunker:
    def __init__(self, chunk_size=800, chunk_overlap=120):
        if chunk_size < 100:
            raise ValueError("chunk_size must be at least 100 characters.")
        if not 0 <= chunk_overlap < chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size.")
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    @staticmethod
    def _normalize(text):
        text = text.replace("\x00", " ").replace("\r\n", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

    def _split_text(self, text):
        text = self._normalize(text)
        chunks = []
        start = 0

        while start < len(text):
            end = min(start + self.chunk_size, len(text))
            if end < len(text):
                minimum_break = start + self.chunk_size // 2
                candidates = [
                    text.rfind(separator, minimum_break, end)
                    for separator in ("\n\n", ". ", "\n", " ")
                ]
                boundary = max(candidates)
                if boundary >= minimum_break:
                    end = boundary + 1

            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            if end >= len(text):
                break
            next_start = max(0, end - self.chunk_overlap)
            start = next_start if next_start > start else end

        return chunks

    def chunk_text(self, text, metadata=None):
        chunks = self._split_text(text)
        base_metadata = dict(metadata or {})
        return [
            {
                "text": chunk,
                "metadata": {
                    **base_metadata,
                    "chunk_index": index,
                    "chunks_on_page": len(chunks),
                    "character_count": len(chunk),
                },
            }
            for index, chunk in enumerate(chunks)
        ]

    def chunk_documents(self, documents):
        chunks = []
        for document_index, document in enumerate(documents):
            metadata = dict(document.get("metadata", {}))
            metadata["document_index"] = document_index
            chunks.extend(self.chunk_text(document.get("text", ""), metadata))
        return chunks
