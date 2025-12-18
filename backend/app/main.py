"""
FastAPI application entry point.

Responsibilities:
- Create FastAPI app
- Configure CORS
- Mount API routers
- Provide health check
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.ask import router as ask_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="RAG Q&A Backend",
        description="Retrieval-Augmented Generation API using Gemini 2.5 Pro",
        version="1.0.0",
    )

    # CORS for frontend (Next.js)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # tighten in prod
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routers
    app.include_router(ask_router)

    # Health check
    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()
