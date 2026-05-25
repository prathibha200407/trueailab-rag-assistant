from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.rag import load_documents, search_documents
from app.llm import generate_response

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

conversation_history = {}


class ChatRequest(BaseModel):
    message: str
    session_id: str


@app.on_event("startup")
def startup_event():
    print("Loading documents and generating embeddings...")
    load_documents()


@app.get("/")
def home():
    return {"message": "TRUEAILAB RAG Assistant Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/chat")
def chat(request: ChatRequest):
    query = request.message.strip()
    session_id = request.session_id.strip()

    if not query:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    retrieved_chunks = search_documents(query, top_k=3)

    if not retrieved_chunks:
        return {
            "response": "I could not find relevant information in the documents.",
            "sources": []
        }

    best_score = retrieved_chunks[0]["score"]

    if best_score < 0.45:
        return {
            "response": "I could not find relevant information in the documents.",
            "sources": [
                {"title": item["title"], "score": item["score"]}
                for item in retrieved_chunks
            ]
        }

    context = "\n\n".join(
        [f"Title: {item['title']}\nContent: {item['content']}" for item in retrieved_chunks]
    )

    history = conversation_history.get(session_id, [])
    history_text = "\n".join(history[-5:])

    answer = generate_response(query, context, history_text)

    if answer == "LLM_UNAVAILABLE":
        answer = (
            f"Here’s the most relevant information I found from the knowledge base:\n\n"
            f"{retrieved_chunks[0]['content']}\n\n"
            f"This answer was generated using semantic similarity search over embedded documents."
        )

    history.append(f"User: {query}")
    history.append(f"Assistant: {answer}")
    conversation_history[session_id] = history[-10:]

    return {
        "response": answer,
        "sources": [
            {"title": item["title"], "score": item["score"]}
            for item in retrieved_chunks
        ],
    }