import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_response(user_question, context, history=""):
    prompt = f"""
You are an advanced AI assistant using Retrieval-Augmented Generation (RAG).

Your job:
- Answer clearly and professionally
- Use only the retrieved context
- Give concise but informative explanations
- Make responses sound natural and human-like
- If context is insufficient, honestly say you don't know

Conversation History:
{history}

Retrieved Context:
{context}

User Question:
{user_question}

Generate a clean and helpful answer:
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception:
        return "LLM_UNAVAILABLE" 
    