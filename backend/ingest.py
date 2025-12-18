"""
Offline ingestion script.

Responsibilities:
- Load a single large PDF
- Extract text page by page
- Chunk text with overlap
- Generate embeddings
- Persist FAISS index + metadata

Run:
    python backend/ingest.py
or:
    ./docker.sh ingest
"""

import os
import json
from pathlib import Path
from typing import List, Dict

import faiss
import numpy as np
from tqdm import tqdm
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# =========================
# Configuration
# =========================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data" / "raw"
VECTORSTORE_DIR = PROJECT_ROOT / "vectorstore" / "faiss"

PDF_FILENAME = "Schatzinsel_E.pdf"   # <-- rename if needed

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

CHUNK_SIZE = 800        # approx tokens
CHUNK_OVERLAP = 150

FAISS_INDEX_FILE = VECTORSTORE_DIR / "index.faiss"
METADATA_FILE = VECTORSTORE_DIR / "metadata.json"


# =========================
# Utilities
# =========================

def load_pdf_pages(pdf_path: Path) -> List[Dict]:
    """
    Load PDF and return list of pages with text + page number.
    """
    reader = PdfReader(str(pdf_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = text.strip()

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    return pages


def chunk_text(
    text: str,
    chunk_size: int,
    overlap: int
) -> List[str]:
    """
    Chunk text using word-based sliding window.
    """
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]
        chunks.append(" ".join(chunk))
        start = end - overlap

        if start < 0:
            start = 0

    return chunks


def build_chunks(pages: List[Dict]) -> List[Dict]:
    """
    Create chunks with metadata from pages.
    """
    all_chunks = []

    for page in pages:
        page_chunks = chunk_text(
            page["text"],
            CHUNK_SIZE,
            CHUNK_OVERLAP
        )

        for i, chunk in enumerate(page_chunks):
            all_chunks.append({
                "text": chunk,
                "source": PDF_FILENAME,
                "page": page["page"],
                "chunk_id": f"{PDF_FILENAME}_p{page['page']}"
            })

    return all_chunks


# =========================
# Main Ingestion Logic
# =========================

def main() -> None:
    print("=== RAG Ingestion Started ===")

    pdf_path = DATA_DIR / PDF_FILENAME
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Load PDF
    print("Loading PDF...")
    pages = load_pdf_pages(pdf_path)
    print(f"Loaded {len(pages)} pages")

    # 2. Chunk text
    print("Chunking text...")
    chunks = build_chunks(pages)
    print(f"Created {len(chunks)} chunks")

    # 3. Load embedding model
    print("Loading embedding model...")
    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    # 4. Generate embeddings
    print("Generating embeddings...")
    texts = [c["text"] for c in chunks]
    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    # 5. Build FAISS index
    print("Building FAISS index...")
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)

    # 6. Persist index
    print("Saving FAISS index...")
    faiss.write_index(index, str(FAISS_INDEX_FILE))

    # 7. Persist metadata
    print("Saving metadata...")
    metadata = [
        {
            "chunk_id": c["chunk_id"],
            "source": c["source"],
            "page": c["page"],
            "text": c["text"]
        }
        for c in chunks
    ]

    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)

    print("=== Ingestion Complete ===")
    print(f"FAISS index saved to: {FAISS_INDEX_FILE}")
    print(f"Metadata saved to: {METADATA_FILE}")


if __name__ == "__main__":
    main()
