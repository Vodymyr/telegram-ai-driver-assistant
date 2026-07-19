from telethon import TelegramClient

from app.core.config import API_ID, API_HASH

client = TelegramClient(
    session="driver_assistant",
    api_id=API_ID,
    api_hash=API_HASH,
)