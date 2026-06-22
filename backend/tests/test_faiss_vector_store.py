import unittest

import faiss
import numpy as np

from app.nlp.faiss_vector_store import FaissVectorStore


class FaissVectorStoreSearchTests(unittest.TestCase):
    def setUp(self):
        self.store = FaissVectorStore.__new__(FaissVectorStore)
        self.store.index = faiss.IndexFlatIP(2)
        vectors = np.asarray([[1.0, 0.0], [0.0, 1.0]], dtype="float32")
        self.store.index.add(vectors)
        self.store.chunks = [
            {"text": "first", "metadata": {"page": 1}},
            {"text": "second", "metadata": {"page": 2}},
        ]

    def test_returns_cosine_scores_and_caps_top_k(self):
        results = self.store.search([1.0, 0.0], top_k=10, minimum_score=0.5)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["text"], "first")
        self.assertAlmostEqual(results[0]["score"], 1.0)

    def test_rejects_wrong_embedding_dimension(self):
        with self.assertRaisesRegex(ValueError, "expected 2"):
            self.store.search([0.0, 0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
