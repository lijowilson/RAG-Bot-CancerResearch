#main.py

from loader import load_jsonl
from chunker import chunk_text
from embedder import embed_texts
from chroma_client import get_collection
from tqdm import tqdm
from config import TCGA_RAG_JSONL_FILE


def main():
    collection = get_collection()

    ids = []
    documents = []
    metadatas = []

    print("Loading and processing documents...")

    for record in tqdm(load_jsonl(TCGA_RAG_JSONL_FILE)):
        base_id = record["id"]
        text = record["text"]

        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):
            ids.append(f"{base_id}_{i}")
            documents.append(chunk)
            metadatas.append({"source_id": base_id})

        # Batch insert (important for memory)
        if len(documents) >= 100:
            embeddings = embed_texts(documents)

            collection.add(
                ids=ids,
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas
            )

            ids, documents, metadatas = [], [], []

    # Final flush
    if documents:
        embeddings = embed_texts(documents)

        collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    print(" Data successfully indexed into ChromaDB")


if __name__ == "__main__":
    main()