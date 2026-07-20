from app.telegram.client import client


async def get_last_messages(chat_name: str, limit: int = 10):
    async for message in client.iter_messages(dialog.entity, limit=limit):

        if not message.text:
            continue

        sender = await message.get_sender()

        print("=" * 70)
        print(f"Date: {message.date}")

        if sender:
            print(
                f"Author: {getattr(sender, 'first_name', '')} "
                f"{getattr(sender, 'last_name', '')}"
            )

        print(message.text)