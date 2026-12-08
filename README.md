
# AI-Powered Study Assistant

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions using document-grounded AI responses.

## Project Overview

The goal of this project is to build an AI-powered study assistant that retrieves relevant information from uploaded academic documents and generates answers grounded in those documents.

The application will support document ingestion, semantic search, source citations, and question answering.

## Current Development Stage

Phase 1: Document Ingestion

### Completed

- Project structure and Python virtual environment setup
- PDF text extraction using PyMuPDF
- Text cleaning and whitespace normalization
- Page-wise fixed-size text chunking
- Configurable chunk size and overlap
- Preservation of source filename, page number, and unique chunk ID
- Chunk-size statistics and overlap validation

### Current Chunking Configuration

| Parameter | Value |
|---|---|
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |
| PDF pages processed | 19 |
| Chunks generated | 178 |

*Statistics are from the initial experiment using the RAG research paper.*

## Technology Stack

- Python
- PyMuPDF
- FastAPI (planned)
- React (planned)
- ChromaDB (planned)
- Sentence Transformers (planned)
- LangChain (planned)

## Project Structure

```text
study-assistant-rag/
├── backend/
├── data/
├── docs/
├── experiments/
│   ├── pdf_extraction.py
│   ├── text_cleaning.py
│   └── chunking.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Upcoming Work

- Generate text embeddings
- Store embeddings in a vector database
- Implement semantic retrieval
- Integrate an LLM for grounded question answering
- Build a FastAPI backend
- Develop a React frontend
- Implement page-level source citations
- Evaluate retrieval quality and answer accuracy
- Deploy the application
