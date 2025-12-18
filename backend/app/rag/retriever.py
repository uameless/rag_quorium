"""
Retriever module.

Responsibilities:
- Embed user query
- Perform similarity search
- Return retrieved chunks in a clean structure
"""

from pathlib import Path
from typing import List, Dict

from backend.app.rag.embeddings import EmbeddingModel
from backend.app.rag.vectorstore import VectorStore


class Retriever:
    def __init__(
        self,
        vectorstore_path: Path,
        embedding_model_name: str = "all-MiniLM-L6-v2",
        top_k: int = 4
    ) -> None:
        self.top_k = top_k
        self.embedder = EmbeddingModel(embedding_model_name)
        self.vectorstore = VectorStore(vectorstore_path)

    def retrieve(self, question: str) -> List[Dict]:
        """
        Retrieve top-k relevant chunks for a question.
        """
        query_embedding = self.embedder.embed_query(question)

        results = self.vectorstore.similarity_search(
            query_embedding=query_embedding,
            top_k=self.top_k
        )

        return results