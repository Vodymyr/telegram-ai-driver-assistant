from app.database.database import SessionLocal
from app.models.chat import Chat


def sync_chats(dialogs):
    session = SessionLocal()

    for dialog in dialogs:

        exists = (
            session.query(Chat)
            .filter(Chat.name == dialog.name)
            .first()
        )

        if exists:
            continue

        chat = Chat(
            name=dialog.name,
            enabled=True,
            category="unknown",
        )

        session.add(chat)

        print(f"Added chat: {dialog.name}")

    session.commit()
    session.close()