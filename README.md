# RAG Bot — Cancer Research 🧬

A Retrieval-Augmented Generation (RAG) system built on top of the [GDC (Genomic Data Commons)](https://gdc.cancer.gov/) cancer dataset. It allows researchers and clinicians to ask natural language questions about cancer patient data, with answers grounded in real TCGA (The Cancer Genome Atlas) case records.

---

## Architecture Overview

```
RAG-Bot-CancerResearch/
├── ingestion/          # Fetches cancer case data from the GDC API
├── vector_storage/     # Embeds and indexes data into ChromaDB
└── api-layer/          # FastAPI service that handles RAG queries via Ollama
```

The system is composed of three independently runnable subprojects that work as a pipeline:

```
GDC API → [ingestion] → JSONL file → [vector_storage] → ChromaDB → [api-layer] → User
```

---

## Subprojects

| Subproject | Description |
|---|---|
| [`ingestion`](./ingestion/README.md) | Downloads and formats TCGA cancer case records from the GDC API |
| [`vector_storage`](./vector_storage/README.md) | Chunks, embeds, and stores records into a ChromaDB vector database |
| [`api-layer`](./api-layer/README.md) | FastAPI app that retrieves context and queries a local LLM via Ollama |

---

## Tech Stack

| Component | Technology |
|---|---|
| Data Source | [GDC API](https://gdc.cancer.gov/developers/gdc-application-programming-interface-api) (TCGA cancer cases) |
| Vector Database | [ChromaDB](https://www.trychroma.com/) |
| Embedding Model | `all-MiniLM-L6-v2` (via `sentence-transformers`) |
| LLM | [Ollama](https://ollama.com/) (`llama3.1`) |
| API Framework | [FastAPI](https://fastapi.tiangolo.com/) |

---

## Getting Started

Follow the steps in order:

### Step 1 — Ingest Data
```bash
cd ingestion
pip install -r requirements.txt
python main.py
```
This fetches cancer case records from the GDC API and saves them to `ingestion/resources/tcga_full_rag.jsonl`.

### Step 2 — Build Vector Store
```bash
cd vector_storage
pip install -r requirements.txt
python main.py
```
This embeds and indexes the JSONL data into ChromaDB at `vector_storage/resources/chroma_db`.

### Step 3 — Start the API
```bash
cd api-layer
pip install -r requirements.txt
uvicorn app:app --reload
```
The API will be available at `http://localhost:8000`.

### Step 4 — Ask a Question
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the most common cancer types in female patients?"}'
```

---

## Prerequisites

- Python 3.x+
- [Ollama](https://ollama.com/) installed and running locally with `llama3.1` pulled:
  ```bash
  ollama pull llama3.1
  ```

---

## License

This project is licensed under the terms of the [LICENSE](./LICENSE) file.
