from sqlalchemy.orm import Session

from app.models.processed_message import ProcessedMessage


def is_processed(session: Session, chat_name: str, message_id: int) -> bool:
    return (
        session.query(ProcessedMessage)
        .filter_by(
            chat_name=chat_name,
            message_id=message_id,
        )
        .first()
        is not None
    )


def mark_as_processed(session: Session, chat_name: str, message_id: int):
    processed = ProcessedMessage(
        chat_name=chat_name,
        message_id=message_id,
    )

    session.add(processed)
    session.commit()