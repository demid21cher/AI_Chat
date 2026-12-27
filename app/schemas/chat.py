from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=4000,
        description="User message sent to AI",
    )

class ChatResponse(BaseModel):
    response: str = Field(
        description="AI-generated response",
    )