# RAG_application
# RAG Knowledge Assistant

A Retrieval-Augmented Generation (RAG) based knowledge assistant that allows users to upload PDF documents and ask questions based on their content.

The application retrieves relevant information from uploaded documents and uses a locally running Large Language Model (LLM) to generate context-aware answers.

This project is built as a hands-on learning project to explore RAG, semantic search, vector databases, LLM integration, and backend development using Python.

## What is this application?

The RAG Knowledge Assistant helps users interact with their documents using natural language.

Instead of asking an LLM to answer from its general knowledge, the application retrieves relevant text from the uploaded documents and provides that information as context to the LLM.

This helps generate answers grounded in the user's documents and allows the application to identify when relevant information is not available.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| FastAPI | REST API framework |
| Sentence Transformers | Generate text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Store and retrieve vector embeddings |
| Ollama | Run the local LLM |
| Llama 3.2 | Generate answers |
| PyPDF | Extract text from PDF documents |
| Pytest | Automated testing |

## System Overview

The following diagram illustrates the system architecture and end-to-end workflow of the RAG Knowledge Assistant, from PDF ingestion and embedding generation to semantic retrieval and LLM-based answer generation.

![RAG Knowledge Assistant System Overview](docs/rag-system-overview.png)

## Project Structure

```text
rag-knowledge-assistant/
│
├── app/
│   ├── api/
│   │   ├── upload.py
│   │   └── chat.py
│   │
│   ├── services/
│   │   ├── document_loader.py
│   │   ├── text_splitter.py
│   │   ├── embedding.py
│   │   ├── vector_store.py
│   │   ├── retrieval.py
│   │   ├── llm_service.py
│   │   └── rag_service.py
│   │
│   ├── config.py
│   └── main.py
│
├── data/
│   ├── uploads/
│   └── chroma_db/
│
├── tests/
│   ├── test_text_splitter.py
│   └── test_rag_service.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Prerequisites

Before running the application locally, install:

- Python 3.11
- Git
- Ollama
- A local Ollama model such as `llama3.2`

Download Ollama from:

https://ollama.com

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Prasanna616/RAG_application.git
```

Navigate to the project directory:

```bash
cd RAG_application
```

### 2. Create a virtual environment

```bash
python3.11 -m venv myenv
```

Activate the environment on macOS or Linux:

```bash
source myenv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
APP_NAME=RAG Knowledge Assistant
ENVIRONMENT=development

UPLOAD_DIR=data/uploads
CHROMA_DB_DIR=data/chroma_db

EMBEDDING_MODEL=all-MiniLM-L6-v2
```

The `.env` file is excluded from Git to prevent sensitive configuration from being committed.

### 5. Start Ollama

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Run the model:

```bash
ollama run llama3.2
```

Ollama runs locally and provides the LLM API used by the application.

### 6. Start the FastAPI application

From the project root:

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents/upload` | Upload and process a PDF |
| GET | `/documents/list` | List documents stored in the vector database |
| DELETE | `/documents/{filename}` | Delete document chunks from ChromaDB |
| POST | `/chat/ask` | Ask a question using RAG |

### Upload a document

Use the Swagger UI to upload a PDF through:

```text
POST /documents/upload
```

The application extracts the text, splits it into chunks, generates embeddings, and stores them in ChromaDB.

### Ask a question

Endpoint:

```text
POST /chat/ask
```

Example request:

```json
{
  "question": "What is Kubernetes?"
}
```

Example response:

```json
{
  "question": "What is Kubernetes?",
  "answer": "The answer generated using the retrieved document context.",
  "sources": [
    {
      "filename": "kubernetes-guide.pdf",
      "chunk_index": 2
    }
  ]
}
```

The answer and source information depend on the documents uploaded to the application.

### List documents

```text
GET /documents/list
```

Returns the unique filenames currently stored in ChromaDB.

### Delete a document

```text
DELETE /documents/{filename}
```

Removes the document's stored chunks and embeddings from ChromaDB.

## Running Automated Tests

The project uses Pytest for automated testing.

Install Pytest:

```bash
pip install pytest
```

Run all tests from the project root:

```bash
python -m pytest -v
```

Current tests cover:

- Text chunk creation
- Chunk overlap
- Empty text handling
- RAG service answer generation
- RAG service behavior when no relevant chunks are found


## Security and Privacy

This project is designed to run locally using Ollama.

Uploaded documents and ChromaDB data are stored locally in the configured data directories.

Do not upload confidential documents, employment agreements, personal information, or company-specific documents to a public GitHub repository.

Ensure that `.env`, uploaded PDFs, and ChromaDB data are excluded from version control.

## Learning Objectives

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Semantic search
- Text embeddings
- Vector databases
- FastAPI backend development
- Local LLM integration
- API development and testing
- Document processing pipelines

