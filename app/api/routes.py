from fastapi import APIRouter, HTTPException
from groq import APIError

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.ai_service import generate_response

import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api")


@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "AI Chat API is running",
    }


@router.get("/info")
def get_api_info():
    return {
        "name": "AI Chat API",
        "version": "1.0.0",
        "description": "AI-powered chat application",
    }

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        logger.info("AI отримав запрос")
        answer = await generate_response(request.message, request.history)
        logger.info("AI відповідь успішна")
    except APIError as exc:
        logger.exception("AI сталася помилка запросу")
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed",
        ) from exc

    return ChatResponse(response=answer)



