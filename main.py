import asyncio

from app.ai.summarizer import summarize_messages
from app.core.config import PHONE
from app.services.telegram_reader import read_messages
from app.telegram.client import client
from app.telegram.dialogs import get_dialogs
from app.database.init_db import init_db
from app.services.opportunity_service import save_opportunities
from app.database.database import SessionLocal
from app.services.processed_message_service import mark_as_processed
from app.services.chat_service import get_enabled_chats
from app.services.chat_sync_service import sync_chats
from app.services.chat_classifier_service import classify_chats

async def main():
    init_db()

    print("Connecting to Telegram...")

    await client.start(phone=PHONE)

    print("Connected successfully!\n")

    dialogs = await get_dialogs()

    sync_chats(dialogs)

    classify_chats()

    for chat in get_enabled_chats():

        messages = await read_messages(
            chat_name=chat.name,
            limit=20,
        )

        for message in messages:
            summary = await summarize_messages([message])

            save_opportunities(summary)

            session = SessionLocal()

            mark_as_processed(
                session,
                chat.name,
                message["id"],
            )

            session.close()

            print("=" * 70)
            print(summary)

    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())