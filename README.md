
# PDF RAG Assistant

An AI-powered document question-answering
application built using Retrieval-Augmented Generation.

## Project Overview

PDF RAG Assistant allows users to upload PDF
documents and ask questions about their contents.

The application retrieves relevant document
chunks and provides context-grounded answers
using a Large Language Model.

## Technologies Used

### Backend
- Python
- FastAPI
- Pydantic

### AI and RAG
- Retrieval-Augmented Generation
- Embeddings
- ChromaDB
- OpenRouter API

### Frontend
- React
- JavaScript
- Axios

## Features

- PDF document ingestion
- PDF text extraction
- Text chunking
- Embedding generation
- Vector database storage
- Semantic retrieval
- Context-based answer generation
- Source citations
- REST API integration
- React user interface

## RAG Workflow

1. User uploads a PDF.
2. Text is extracted from the PDF.
3. Text is divided into chunks.
4. Embeddings are generated.
5. Embeddings are stored in ChromaDB.
6. User submits a question.
7. Relevant chunks are retrieved.
8. Retrieved context is sent to the LLM.
9. The answer and source information
   are returned to the user.

## Installation

Clone the repository:

git clone YOUR_REPOSITORY_URL

Install backend dependencies:

pip install -r backend/requirements.txt

Configure environment variables using
the provided .env.example files.

Start the backend:

uvicorn main:app --reload

Start the frontend:

npm install
npm run dev

