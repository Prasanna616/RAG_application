import requests
import os

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/chat"

)

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)

def generate_answer(question: str, context: str) -> str:
    prompt = f"""
    You are a helpful knowledge assistant.

    Answer the question using only the
    information provided in the context.

    If the answer is not avilable in the 
    context, clearly say that you don't know.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]