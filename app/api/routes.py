from fastapi import APIRouter, HTTPException
from groq import APIError

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.ai_service import generate_response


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
        answer = await generate_response(request.message)

    except APIError as exc:
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed",
        ) from exc

    return ChatResponse(response=answer)



