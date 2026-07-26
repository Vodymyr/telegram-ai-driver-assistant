from app.telegram.client import client


async def get_dialogs():
    dialogs = await client.get_dialogs()

    print("\n=== Your chats ===\n")

    for dialog in dialogs:
        print(dialog.name)

    return dialogs