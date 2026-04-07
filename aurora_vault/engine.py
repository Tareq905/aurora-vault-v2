import os
import pickle

from .config import ensure_index_exists, get_paths
from .index import VectorIndex
from .pipeline import RAGPipeline
from .models import SimpleLLM
from .interface import show_ready


class VaultEngine:
    def __init__(self, base_path=None):
        self.base_path = base_path

        # ❌ DO NOT initialize embedder here
        self.embedder = None

        self.index = VectorIndex()
        self.pipeline = None  # will be initialized later
        self.model = SimpleLLM()

    # ✅ Lazy load embedder
    def _ensure_embedder(self):
        if self.embedder is None:
            from .embeddings import Embedder  # lazy import
            self.embedder = Embedder()
            self.pipeline = RAGPipeline(self.embedder, self.index)

    # ✅ Check if index exists
    def is_initialized(self):
        _, index_path = get_paths(self.base_path)
        return os.path.exists(index_path)

    # ❌ Disabled build
    def build(self):
        raise RuntimeError(
            "Build process is disabled. Aurora Vault uses a prebuilt index."
        )

    # ✅ Load index (NO embedder needed here)
    def load(self):
        index_path = ensure_index_exists(self.base_path)

        with open(index_path, "rb") as f:
            data = pickle.load(f)

        self.index.vectors = data["vectors"]
        self.index.texts = data["texts"]

        show_ready()

    # ✅ Semantic search
    def search(self, query, top_k=5):
        if not self.is_initialized():
            return []

        # 🔥 Load embedder only when needed
        self._ensure_embedder()

        return self.pipeline.query(query, top_k)

    # ✅ RAG + LLM response
    def ask(self, query, top_k=5):
        results = self.search(query, top_k)
        context = [r["text"] for r in results]

        return self.model.generate(query, context)