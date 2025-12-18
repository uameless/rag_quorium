"""
POST /ask endpoint.

Responsibilities:
- Receive user question
- Run retrieval
- Build grounded prompt
- Generate answer with LLM
- Return answer + sources
"""

from pathlib import Path
from fastapi import APIRouter, HTTPException

from backend.app.schemas.request import AskRequest
from backend.app.schemas.response import AskResponse
from backend.app.rag.retriever import Retriever
from backend.app.rag.prompt import build_prompt
from backend.app.rag.generator import Generator


router = APIRouter()


# -------------------------
# Initialize RAG components
# -------------------------

VECTORSTORE_PATH = Path("vectorstore/faiss")

retriever = Retriever(
    vectorstore_path=VECTORSTORE_PATH,
    top_k=4
)

generator = Generator()


# -------------------------
# Endpoint
# -------------------------

@router.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest) -> AskResponse:
    """
    Answer a question using RAG.
    """
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    # 1. Retrieve relevant chunks
    chunks = retriever.retrieve(question)

    if not chunks:
        return AskResponse(
            answer="I don't know based on the provided document.",
            sources=[]
        )

    # 2. Build grounded prompt
    prompt = build_prompt(question, chunks)

    # 3. Generate answer
    answer = generator.generate(prompt)

    # 4. Extract unique sources (with pages)
    sources = sorted(
        {
            f"{c['source']}#page={c['page']}"
            for c in chunks
        }
    )

    return AskResponse(
        answer=answer,
        sources=sources
    )