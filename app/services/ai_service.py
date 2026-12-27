from groq import AsyncGroq

from app.core.config import settings


client = AsyncGroq(
    api_key=settings.GROQ_API_KEY,
)


async def generate_response(message: str) -> str:
    response = await client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful Python programming assistant.",
            },
            {
                "role": "user",
                "content": message,
            }
        ],
    )
    return response.choices[0].message.content or ""


async def close_client() -> None:
    await client.close()
