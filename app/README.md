# Conversational RAG Backend System

## Overview

This project implements a production-style Conversational Retrieval-Augmented Generation (RAG) backend using FastAPI.

The system supports:

* PDF and TXT document ingestion
* Multiple chunking strategies
* Embedding generation
* Vector storage using Qdrant
* Metadata storage using PostgreSQL
* Multi-turn conversational RAG
* Redis-based chat memory
* Interview booking using LLM-powered information extraction

---

## Architecture

```text
Client
  │
  ▼
FastAPI
  │
  ├── Document Ingestion API
  │       │
  │       ├── Text Extraction
  │       ├── Chunking
  │       ├── Embeddings
  │       └── Qdrant
  │
  ├── Conversational RAG API
  │       │
  │       ├── Redis Memory
  │       ├── Retriever
  │       ├── Prompt Builder
  │       └── OpenAI
  │
  └── Interview Booking API
          │
          ├── Intent Detection
          ├── Information Extraction
          └── PostgreSQL
```

---

## Technology Stack

| Component         | Technology            |
| ----------------- | --------------------- |
| Backend           | FastAPI               |
| Vector Database   | Qdrant                |
| Metadata Database | PostgreSQL            |
| Memory Store      | Redis                 |
| Embeddings        | Sentence Transformers |
| LLM               | OpenAI GPT-4o Mini    |
| ORM               | SQLAlchemy            |
| Migration         | Alembic               |
| Containerization  | Docker                |

---

## Project Structure

```text
rag-backend/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Features

### Document Ingestion API

* Upload PDF files
* Upload TXT files
* Recursive chunking
* Paragraph chunking
* Embedding generation
* Qdrant vector storage
* PostgreSQL metadata storage

### Conversational RAG API

* Custom retrieval implementation
* No RetrievalQAChain used
* Redis-based chat memory
* Multi-turn conversation support
* Source-aware context retrieval

### Interview Booking API

* Booking intent detection
* LLM-based extraction
* Name extraction
* Email extraction
* Date extraction
* Time extraction
* PostgreSQL persistence

---

## API Endpoints

### Upload Document

```http
POST /documents/upload
```

Parameters:

```text
file
chunk_strategy
```

Supported chunk strategies:

```text
recursive
paragraph
```

---

### Chat Query

```http
POST /chat/query
```

Request:

```json
{
  "session_id": "abc123",
  "query": "What is machine learning?"
}
```

---

### Interview Booking

```http
POST /booking
```

Request:

```json
{
  "message": "My name is Bibek. Schedule an interview tomorrow at 2 PM. Email: bibek@example.com"
}
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd rag-backend
```

### Create Environment File

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_key

POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=ragdb

POSTGRES_HOST=postgres
POSTGRES_PORT=5432

REDIS_HOST=redis
REDIS_PORT=6379

QDRANT_HOST=qdrant
QDRANT_PORT=6333
```

---

## Run with Docker

```bash
docker-compose up --build
```

---

## Access API

Swagger UI:

```text
http://localhost:8000/docs
```

OpenAPI JSON:

```text
http://localhost:8000/openapi.json
```

---

## Design Decisions

* Custom retrieval logic implemented without RetrievalQAChain.
* Redis used for conversation persistence.
* Qdrant selected for vector storage.
* PostgreSQL used for structured metadata and bookings.
* Modular architecture for maintainability and scalability.

---

## Future Improvements

* JWT Authentication
* Role-based Access Control
* Streaming Responses
* Hybrid Search
* Reranking
* Async Qdrant Operations
* CI/CD Pipeline
* Monitoring and Observability

---

## Author

Bibek Panday

Backend Engineer Assessment Submission
