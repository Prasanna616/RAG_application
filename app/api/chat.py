from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.rag_service import ask_question

import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/chat",tags=["Chat"])

class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=2000
    )

@router.post("/ask")
def chat(request: ChatRequest):

    try:
        result = ask_question(request.question)
        return result

    except Exception as exc:
        logger.exception("LLM generation failed")
        raise HTTPException(
            status_code=500,
            detail="Unable to genearte answer"
        )from exc