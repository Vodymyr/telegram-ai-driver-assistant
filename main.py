import asyncio

from app.ai.summarizer import summarize_messages
from app.core.config import PHONE
from app.services.telegram_reader import read_messages
from app.telegram.client import client
from app.telegram.dialogs import get_dialogs
from app.database.init_db import init_db
from app.services.opportunity_service import save_opportunities


async def main():
    init_db()

    print("Connecting to Telegram...")

    await client.start(phone=PHONE)

    print("Connected successfully!\n")

    await get_dialogs()

    messages = await read_messages(
        chat_name="Чат водіїв Іспанії 🇪🇸",
        limit=20,
    )

    summary = await summarize_messages(messages)

    save_opportunities(summary)

    print("\n")
    print("=" * 70)
    print(summary)

    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())