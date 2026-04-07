import numpy as np


class VectorIndex:
    def __init__(self):
        self.vectors = []
        self.texts = []

    def add(self, embeddings, texts):
        self.vectors.extend(embeddings)
        self.texts.extend(texts)

    def search(self, query_vector, top_k=3):
        scores = []

        for i, vec in enumerate(self.vectors):
            score = self._cosine_similarity(query_vector, vec)
            scores.append((score, self.texts[i]))

        scores.sort(reverse=True, key=lambda x: x[0])

        return [text for _, text in scores[:top_k]]

    def _cosine_similarity(self, a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9)