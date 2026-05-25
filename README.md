# TRUEAILAB – Production Grade GenAI Assistant with RAG

A modern Retrieval-Augmented Generation (RAG) based AI Assistant built using FastAPI, Gemini API, embeddings, cosine similarity search, and a modern frontend UI.

---

# Features

- Retrieval-Augmented Generation (RAG)
- Embedding-based semantic search
- Gemini API integration
- FastAPI backend
- Modern responsive frontend
- Conversation memory
- Similarity threshold handling
- Context-aware responses
- Local session management
- CORS enabled
- Error handling
- Source retrieval display

---

# Tech Stack

## Backend
- Python
- FastAPI
- Gemini API
- NumPy

## Frontend
- HTML
- CSS
- JavaScript

## AI / RAG
- Gemini Embeddings
- Cosine Similarity Search
- Retrieval-Augmented Generation

---

# Project Structure

```bash
trueailab-rag-assistant/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── embeddings.py
│   │   ├── llm.py
│   │   └── rag.py
│   │
│   ├── docs.json
│   ├── main.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md 


RAG Workflow
Step 1 – Load Documents

Documents are loaded from docs.json.

Step 2 – Generate Embeddings

Each document is converted into vector embeddings using Gemini Embedding API.

Step 3 – Store Embeddings

Embeddings are stored in memory.

Step 4 – User Query

User sends a question through the frontend.

Step 5 – Query Embedding

The query is converted into embeddings.

Step 6 – Similarity Search

Cosine similarity is used to retrieve the most relevant documents.

Step 7 – Context Building

Top matching chunks are combined into context.

Step 8 – Response Generation

The LLM generates a grounded response using retrieved context.

Embedding Strategy

The application uses:

gemini-embedding-001

Each document content is transformed into a high-dimensional embedding vector.

These vectors are compared using cosine similarity.

Similarity Search Logic

Cosine similarity is used for semantic retrieval.

Formula:

similarity = dot(A, B) / (norm(A) * norm(B))

Top-K relevant chunks are retrieved and passed into the prompt.

Prompt Design

The prompt contains:

Conversation history
Retrieved context
User query

This ensures:

grounded responses
contextual understanding
reduced hallucinations
API Endpoints
Health Check
GET /health

Response:

{
  "status": "healthy"
}
Chat Endpoint
POST /api/chat

Request:

{
  "message": "What is machine learning?",
  "session_id": "test123"
}

Response:

{
  "response": "Machine Learning is a subset of AI...",
  "sources": [
    {
      "title": "Machine Learning",
      "score": 0.70
    }
  ]
}
Installation
Clone Repository
git clone <your-github-repo>
cd trueailab-rag-assistant
Backend Setup
Create Virtual Environment
python -m venv .venv
Activate Environment
Windows
.venv\Scripts\activate
Mac/Linux
source .venv/bin/activate
Install Dependencies
pip install -r requirements.txt
Environment Variables

Create .env

GEMINI_API_KEY=your_api_key_here
Run Backend
uvicorn main:app --reload

Backend URL:

http://127.0.0.1:8000

Swagger Docs:

http://127.0.0.1:8000/docs
Frontend Setup

Open:

frontend/index.html

using:

Live Server extension
or
browser directly
Screenshots
Home Page

(Add Screenshot)

Chat UI

(Add Screenshot)

Swagger API

(Add Screenshot)

Error Handling

The system handles:

invalid requests
missing messages
API failures
quota failures
similarity threshold failures
Future Improvements
JWT Authentication
ChromaDB / FAISS
Multi-document chunking
Persistent chat storage
Deployment on Render/Vercel
Streaming responses
Deployment

Recommended platforms:

Render
Railway
Vercel
Netlify
Author

Prathibha K S