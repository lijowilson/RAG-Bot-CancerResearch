# Vector Storage

Reads the JSONL output from the `ingestion` pipeline, chunks and embeds each record, and stores them in a persistent [ChromaDB](https://www.trychroma.com/) vector database for semantic search.

---

## What It Does

- Loads TCGA case records from the ingestion-generated `.jsonl` file
- Splits each text document into overlapping chunks for better retrieval
- Embeds chunks using the `all-MiniLM-L6-v2` sentence transformer model
- Inserts embeddings and documents into a ChromaDB collection in batches
- Stores the database persistently on disk for use by the API layer

---

## Folder Structure

```
vector_storage/
├── main.py               # Entry point — runs the full indexing pipeline
├── loader.py             # Reads records from JSONL file
├── chunker.py            # Splits documents into overlapping text chunks
├── embedder.py           # Generates embeddings using sentence-transformers
├── chroma_client.py      # Creates/connects to ChromaDB collection
├── config.py             # Configuration (paths, model, chunk settings)
├── requirements.txt      # Python dependencies
└── resources/
    └── chroma_db/        # Persistent ChromaDB storage (auto-created)
```

---

## Setup & Usage

### Prerequisites
Make sure `ingestion` has been run first and `tcga_full_rag.jsonl` exists at:
```
../ingestion/resources/tcga_full_rag.jsonl
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run indexing
```bash
python main.py
```

---

## Configuration

Edit `config.py` to adjust behaviour:

| Setting | Default | Description |
|---|---|---|
| `TCGA_RAG_JSONL_FILE` | `../ingestion/resources/tcga_full_rag.jsonl` | Input data file |
| `CHROMA_DB_DIR` | `./resources/chroma_db` | ChromaDB storage path |
| `COLLECTION_NAME` | `tcga_cases` | ChromaDB collection name |
| `CHUNK_SIZE` | `500` | Characters per chunk |
| `CHUNK_OVERLAP` | `50` | Overlap between chunks |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Sentence transformer model |

---

## How Chunking Works

Each patient text document is split into overlapping windows:

```
|--- chunk 1 (500 chars) ---|
               |--- chunk 2 (500 chars) ---|
                             |--- chunk 3 (500 chars) ---|
         ← 50 char overlap →
```

Overlap ensures that sentences split across chunk boundaries are still retrievable.

---

## Dependencies

| Package | Version |
|---|---|
| `chromadb` | 0.5.0 |
| `sentence-transformers` | 2.7.0 |
| `tqdm` | 4.66.1 |
| `numpy` | 1.26.4 |
