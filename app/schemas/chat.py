from pydantic import BaseModel, Field, field_validator
from typing import Literal

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(
        min_length=1,
    )

    @field_validator("content", mode="before")
    @classmethod
    def validate_content(cls, value: str) -> str:
        if not isinstance(value, str) or value.strip() == "":
            raise ValueError("Повідомленян не може бути пустим")
        return value.strip()


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=4000,
        description="User message sent to AI",
    )
    history: list[ChatMessage] = Field(default_factory=list, max_length=20)

    @field_validator("message", mode="before")
    @classmethod
    def validate_message(cls, value: str) -> str:
        if not isinstance(value, str) or value.strip() == "" :
            raise ValueError("Повідомленян не може бути пустим")
        return value.strip()


class ChatResponse(BaseModel):
    response: str = Field(
        description="AI-generated response",
    )

