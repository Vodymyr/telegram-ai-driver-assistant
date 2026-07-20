import asyncio

from app.ai.summarizer import summarize_messages
from app.core.config import PHONE
from app.services.telegram_reader import read_messages
from app.telegram.client import client
from app.telegram.dialogs import get_dialogs


async def main():
    print("Connecting to Telegram...")

    await client.start(phone=PHONE)

    print("Connected successfully!\n")

    await get_dialogs()

    messages = await read_messages(
        chat_name="Чат водіїв Іспанії 🇪🇸",
        limit=20,
    )

    summary = await summarize_messages(messages)

    print("\n")
    print("=" * 70)
    print(summary)

    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())