class SemanticRetriever:
    def __init__(self, vector_store, minimum_score=0.25):
        self.vector_store = vector_store
        self.minimum_score = minimum_score

    def retrieve(self, query_embedding, top_k):
        return self.vector_store.search(
            query_embedding,
            top_k=top_k,
            minimum_score=self.minimum_score,
        )
