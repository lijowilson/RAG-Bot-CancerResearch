#config.py

CHROMA_DB_DIR = "./resources/chroma_db"
COLLECTION_NAME = "tcga_cases"

TCGA_RAG_JSONL_FILE="../ingestion/resources/tcga_full_rag.jsonl"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

EMBEDDING_MODEL = "all-MiniLM-L6-v2"