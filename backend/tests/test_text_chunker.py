import unittest

from app.nlp.text_chunker import TextChunker


class TextChunkerTests(unittest.TestCase):
    def test_chunks_long_text_with_metadata(self):
        text = "Sentence one. " * 100
        chunks = TextChunker(chunk_size=200, chunk_overlap=30).chunk_text(
            text,
            {"page": 7},
        )

        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(chunk["metadata"]["page"] == 7 for chunk in chunks))
        self.assertTrue(all(len(chunk["text"]) <= 200 for chunk in chunks))

    def test_rejects_invalid_overlap(self):
        with self.assertRaises(ValueError):
            TextChunker(chunk_size=200, chunk_overlap=200)


if __name__ == "__main__":
    unittest.main()
