from fastapi import FastAPI
from pydantic import BaseModel
import chromadb
import requests
from config import CHROMA_DB_DIR, COLLECTION_NAME, OLLAMA_URL, OLLAMA_MODEL

app = FastAPI()

# ChromaDB
client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
collection = client.get_collection(name=COLLECTION_NAME)


class Query(BaseModel):
    question: str


# 1. Retrieve relevant docs
def retrieve_context(query: str):
    results = collection.query(
        query_texts=[query],
        n_results=5
    )

    docs = results["documents"][0]
    return "\n\n".join(docs)


# 2. Call Ollama
def ask_ollama(prompt: str):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


@app.post("/chat")
def chat(q: Query):
    context = retrieve_context(q.question)

    prompt = f"""
You are a medical research assistant researching about cancer.

Use the context below to answer.

Context:
{context}

Question:
{q.question}

Answer clearly and concisely.
"""

    answer = ask_ollama(prompt)

    return {
        "answer": answer
    }