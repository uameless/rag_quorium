"""
Prompt construction for RAG.

Responsibilities:
- Build grounded prompt using retrieved context
- Enforce "answer only from context"
- Attach source/page information implicitly
"""

from typing import List, Dict


SYSTEM_PROMPT = """You are an AI assistant that answers questions
using ONLY the provided context.

Rules:
- Use only the information in the context
- If the answer is not contained in the context, say:
  "I don't know based on the provided document."
- Do NOT make up information
- Be concise and factual
"""


def build_context(chunks: List[Dict]) -> str:
    """
    Build a readable context block from retrieved chunks.
    """
    context_blocks = []

    for chunk in chunks:
        block = (
            f"[Source: {chunk['source']} | Page: {chunk['page']}]\n"
            f"{chunk['text']}"
        )
        context_blocks.append(block)

    return "\n\n---\n\n".join(context_blocks)


def build_prompt(
    question: str,
    chunks: List[Dict]
) -> str:
    """
    Build the final prompt sent to the LLM.
    """
    context = build_context(chunks)

    prompt = f"""{SYSTEM_PROMPT}

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt