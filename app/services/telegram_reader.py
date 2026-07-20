from app.telegram.client import client


async def read_messages(chat_name: str, limit: int = 100):
    messages = []

    async for dialog in client.iter_dialogs():
        if dialog.name != chat_name:
            continue

        async for message in client.iter_messages(dialog.entity, limit=limit):

            if message.action or not message.text:
                continue

            sender = await message.get_sender()

            author = "Unknown"

            if sender:
                if hasattr(sender, "first_name"):
                    first_name = sender.first_name or ""
                    last_name = sender.last_name or ""

                    author = f"{first_name} {last_name}".strip()

                elif hasattr(sender, "title"):
                    author = sender.title

            messages.append(
                {
                    "author": author,
                    "date": message.date.isoformat(),
                    "text": message.text,
                }
            )

        break

    return messages