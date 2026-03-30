from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import numpy as np

app = FastAPI()

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []

class Document(BaseModel):
    text: str

@app.post("/add")
def add_document(doc: Document):
    embedding = model.encode(doc.text).tolist()
    documents.append({
        "text": doc.text,
        "embedding": embedding
    })
    return {"message": "Document added"}

@app.post("/search")
def search(query: Document):
    if not documents:
        return {"error": "No documents stored"}

    query_embedding = model.encode(query.text)

    best_match = None
    best_score = -1

    for doc in documents:
        doc_embedding = np.array(doc["embedding"])
        score = np.dot(query_embedding, doc_embedding)

        if score > best_score:
            best_score = score
            best_match = doc["text"]

    return {
        "query": query.text,
        "best_match": best_match,
        "score": float(best_score)
    }