import faiss
import pickle
import os
from typing import List, Dict
import numpy as np

VECTOR_DB_DIR = "vector/db"
INDEX_FILE = os.path.join(VECTOR_DB_DIR, "science.index")
META_FILE = os.path.join(VECTOR_DB_DIR, "metadata.pkl")


class VectorStore:
    def __init__(self, dim: int):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

        os.makedirs(VECTOR_DB_DIR, exist_ok=True)

    def add(self, embeddings: np.ndarray, metadatas: List[Dict]):
        self.index.add(embeddings)
        self.metadata.extend(metadatas)

    def save(self):
        faiss.write_index(self.index, INDEX_FILE)
        with open(META_FILE, "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self):
        self.index = faiss.read_index(INDEX_FILE)
        with open(META_FILE, "rb") as f:
            self.metadata = pickle.load(f)

    def search(self, query_embedding: np.ndarray, top_k: int = 5):
        distances, indices = self.index.search(query_embedding, top_k)
        results = []

        for idx in indices[0]:
            results.append(self.metadata[idx])

        return results
