# API Layer

A [FastAPI](https://fastapi.tiangolo.com/) service that powers the RAG chatbot. It retrieves relevant cancer case context from ChromaDB and sends it to a locally running [Ollama](https://ollama.com/) LLM to generate answers.

---

## What It Does

- Exposes a `POST /chat` endpoint that accepts a natural language question
- Queries ChromaDB to retrieve the top 5 most semantically relevant patient records
- Constructs a prompt combining the retrieved context and the user's question
- Sends the prompt to a local Ollama LLM (`llama3.1`) and returns the answer

---

## Folder Structure

```
api-layer/
├── app.py              # FastAPI app — routes, retrieval, and Ollama integration
├── config.py           # Configuration (ChromaDB path, Ollama URL, model name)
└── requirements.txt    # Python dependencies
```

---

## Setup & Usage

### Prerequisites

1. Ensure `vector_storage` has been run and ChromaDB is populated at:
   ```
   ../vector_storage/resources/chroma_db
   ```

2. Install and start [Ollama](https://ollama.com/):
   ```bash
   # Install Ollama from https://ollama.com
   ollama pull llama3.1
   ollama serve
   ```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Start the API server
```bash
uvicorn app:app --reload
```

The API will be available at: `http://localhost:8000`

Interactive API docs: `http://localhost:8000/docs`

---

## API Reference

### `POST /chat`

Ask a question about cancer research data.

**Request body:**
```json
{
  "question": "What are the most common cancer types in female patients?"
}
```

**Response:**
```json
{
  "answer": "Based on the patient records, the most common cancer types in female patients are..."
}
```

**Example with curl:**
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What tumor stages are most common in lung cancer cases?"}'
```

---

## Configuration

Edit `config.py` to adjust behaviour:

| Setting | Default | Description |
|---|---|---|
| `CHROMA_DB_DIR` | `../vector_storage/resources/chroma_db` | Path to ChromaDB |
| `COLLECTION_NAME` | `tcga_cases` | ChromaDB collection to query |
| `OLLAMA_URL` | `http://localhost:11434/api/generate` | Ollama API endpoint |
| `OLLAMA_MODEL` | `llama3.1` | LLM model to use |

---

## How RAG Works Here

```
User question
     │
     ▼
ChromaDB query (top 5 semantically similar chunks)
     │
     ▼
Prompt construction:
  "You are a medical research assistant.
   Use the context below to answer.
   Context: [retrieved chunks]
   Question: [user question]"
     │
     ▼
Ollama LLM (llama3.1)
     │
     ▼
Answer returned to user
```

---

## Dependencies

| Package | Version |
|---|---|
| `fastapi` | 0.115.0 |
| `uvicorn` | 0.30.6 |
| `chromadb` | (from vector_storage) |
| `requests` | (standard) |
