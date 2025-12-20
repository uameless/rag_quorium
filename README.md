# RAG Q&A Chatbot

This repository contains a Retrieval-Augmented Generation (RAG) Question & Answer chatbot.
---

## Project Overview

The system is composed of:
- A FastAPI backend implementing the RAG pipeline
- A Next.js frontend providing a chat-style interface
- A FAISS vector store for semantic retrieval
- A Gemini language model for answer generation
- A Docker-based infrastructure for reproducibility

---

## Architecture

User
  -> Frontend (Next.js)
     -> Backend API (FastAPI)
        -> Retriever (FAISS)
           -> Language Model (Gemini)
              -> Answer + Sources

Document ingestion is performed offline.
Embeddings are computed once and stored persistently to ensure fast and reproducible queries.

---

## Repository Structure

├── backend/            

├── frontend/

├── data/

├── vectorstore/

├── docker-compose.yml

├── docker.sh

└── README.md

---

## Environment Configuration

Create a .env file at the project root:

GEMINI_API_KEY=your_api_key_here

---

## Running the Project (Docker)

### Build Docker images

./docker.sh build

### Run document ingestion

./docker.sh ingest

This step:
- Parses the document
- Splits it into chunks
- Generates embeddings
- Stores them in a persistent FAISS index

### Start backend and frontend

./docker.sh up

---

## Accessing the Application

- Frontend (chat UI):
  http://localhost:3000

- Backend API:
  http://localhost:8000/docs

---

## API Usage Example

POST /ask

Request body:
{
  "question": "What is this document about?"
}

Response:
{
  "answer": "...",
  "sources": ["document.pdf#page=12"]
}

---

## Stopping the Application

./docker.sh down

---

## Author

**EL HACHYMI Ahmed Yassine**