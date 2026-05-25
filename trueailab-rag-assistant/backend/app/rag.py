import json
import numpy as np
from app.embeddings import generate_embedding

document_store = []

def cosine_similarity(vec1, vec2):
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)

    return np.dot(vec1, vec2) / (
        np.linalg.norm(vec1) * np.linalg.norm(vec2)
    )

def load_documents():
    global document_store

    with open("docs.json", "r") as file:
        documents = json.load(file)

    for index, doc in enumerate(documents):
        embedding = generate_embedding(doc["content"])

        document_store.append({
            "id": index,
            "title": doc["title"],
            "content": doc["content"],
            "embedding": embedding
        })

    print("Documents loaded successfully!")

def search_documents(query, top_k=3):
    query_embedding = generate_embedding(query)

    scores = []

    for doc in document_store:
        similarity = cosine_similarity(
            query_embedding,
            doc["embedding"]
        )

        scores.append({
            "title": doc["title"],
            "content": doc["content"],
            "score": float(similarity)
        })

    scores = sorted(
        scores,
        key=lambda x: x["score"],
        reverse=True
    )

    return scores[:top_k] 