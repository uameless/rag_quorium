"""
Vector store abstraction.

Responsibilities:
- Load FAISS index from disk
- Load chunk metadata
- Perform similarity search
- Return chunks with metadata
"""

import json
from pathlib import Path
from typing import List, Dict

import faiss
import numpy as np


class VectorStore:
    def __init__(self, vectorstore_dir: Path):
        self.vectorstore_dir = vectorstore_dir
        self.index_path = vectorstore_dir / "index.faiss"
        self.metadata_path = vectorstore_dir / "metadata.json"

        self.index = None
        self.metadata = []

        self._load()

    def _load(self) -> None:
        if not self.index_path.exists():
            raise FileNotFoundError(
                f"FAISS index not found at {self.index_path}. "
                "Did you run ingestion?"
            )

        if not self.metadata_path.exists():
            raise FileNotFoundError(
                f"Metadata file not found at {self.metadata_path}. "
                "Did you run ingestion?"
            )

        # Load FAISS index
        self.index = faiss.read_index(str(self.index_path))

        # Load metadata
        with open(self.metadata_path, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)

        if self.index.ntotal != len(self.metadata):
            raise ValueError(
                "FAISS index size and metadata size do not match"
            )

    def similarity_search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 4
    ) -> List[Dict]:
        """
        Perform similarity search and return top-k chunks.
        """
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)

        query_embedding = query_embedding.astype("float32")

        scores, indices = self.index.search(query_embedding, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            chunk = self.metadata[idx].copy()
            chunk["score"] = float(score)
            results.append(chunk)

        return results
