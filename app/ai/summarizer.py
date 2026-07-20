from openai import AsyncOpenAI

from app.core.config import OPENAI_API_KEY

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def summarize_messages(messages: list[dict]) -> str:
    if not messages:
        return "No messages."

    text = ""

    for message in messages:
        text += (
            f"{message['author']}: "
            f"{message['text']}\n"
        )

    response = await client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an assistant that summarizes "
                    "Telegram chats."
                ),
            },
            {
                "role": "user",
                "content": text,
            },
        ],
    )

    return response.choices[0].message.content