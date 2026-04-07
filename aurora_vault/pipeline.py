class RAGPipeline:
    def __init__(self, embedder, index):
        self.embedder = embedder
        self.index = index

    # 🔁 Used during build (batch processing)
    def build(self, documents):
        embeddings = self.embedder.embed(documents)
        self.index.add(embeddings, documents)

    # 🔍 Used during query
    def query(self, text, top_k=3):
        query_vec = self.embedder.embed([text])[0]
        results = self.index.search(query_vec, top_k)

        return [{"text": r} for r in results]