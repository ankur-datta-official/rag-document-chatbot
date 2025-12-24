import faiss
import numpy as np
import os
import pickle

class FaissVectorStore:
    def __init__(self, dim: int, index_path: str):
        self.dim = dim
        self.index_path = index_path
        self.meta_path = index_path + ".meta"

        # ✅ Ensure directory exists (CRITICAL FIX)
        os.makedirs(os.path.dirname(index_path), exist_ok=True)

        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

        if os.path.exists(self.index_path):
            self._load()

    def add(self, embeddings: np.ndarray, metadatas: list[dict]):
        self.index.add(embeddings)
        self.metadata.extend(metadatas)
        self._save()

    def search(self, query_embedding: np.ndarray, top_k: int = 5):
        query_embedding = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            if idx < len(self.metadata):
                results.append(self.metadata[idx])
        return results

    def _save(self):
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.metadata, f)

    def _load(self):
        self.index = faiss.read_index(self.index_path)
        with open(self.meta_path, "rb") as f:
            self.metadata = pickle.load(f)
