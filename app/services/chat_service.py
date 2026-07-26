from app.database.database import SessionLocal
from app.models.chat import Chat


def get_enabled_chats():
    session = SessionLocal()

    chats = (
        session.query(Chat)
        .filter(Chat.enabled == True)
        .all()
    )

    session.close()

    return chats


def add_chat(name):
    session = SessionLocal()

    chat = Chat(
        name=name,
        enabled=True,
    )

    session.add(chat)
    session.commit()
    session.close()


def disable_chat(name):
    session = SessionLocal()

    chat = (
        session.query(Chat)
        .filter(Chat.name == name)
        .first()
    )

    if chat:
        chat.enabled = False
        session.commit()

    session.close()