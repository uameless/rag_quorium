"""
Embedding model wrapper.

Responsibilities:
- Load the sentence embedding model
- Generate normalized embeddings
- Ensure consistency with ingestion embeddings
"""

from typing import List
import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2"
    ) -> None:
        self.model_name = model_name
        self.model = SentenceTransformer(model_name)

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        """
        Embed a list of texts.

        Returns:
            np.ndarray of shape (n_texts, embedding_dim)
        """
        embeddings = self.model.encode(
            texts,
            batch_size=32,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings.astype("float32")

    def embed_query(self, query: str) -> np.ndarray:
        """
        Embed a single query.
        """
        embedding = self.embed_texts([query])
        return embedding[0]
