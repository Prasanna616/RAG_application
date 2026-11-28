from fastapi import FastAPI

from app.api.upload import router as upload_router
from app.api.chat import router as chat_router


app = FastAPI(
    title="RAG Knowledge Assistance",
    description="AI-powered document question answering system",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message":"Welcome to RAG knowledge Assistant"
    }

@app.get("/health")
def health_check():
    return {
        "status":"healthy",
        "application":"RAG knowledge assistant"
    }


app.include_router(upload_router)
app.include_router(chat_router)