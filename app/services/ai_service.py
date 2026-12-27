from groq import AsyncGroq

from app.core.config import settings

from app.schemas.chat import ChatMessage


client = AsyncGroq(
    api_key=settings.GROQ_API_KEY,
    timeout=settings.GROQ_TIMEOUT,
    max_retries=settings.GROQ_MAX_RETRIES,
)


async def generate_response(message: str, history: list[ChatMessage]) -> str:
    messages = [
        {
            "role": "system",
            "content": "You are a helpful programming assistant.",
        }
    ]
    for chat_message in history:
        messages.append(chat_message.model_dump())

    messages.append({"role": "user", "content": message})

    response = await client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=messages,
    )
    return response.choices[0].message.content or ""


async def close_client() -> None:
    await client.close()
