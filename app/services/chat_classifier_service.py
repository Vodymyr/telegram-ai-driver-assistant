from app.database.database import SessionLocal
from app.models.chat import Chat


KEYWORDS = {
    "driver": [
        "вод",
        "авто",
        "truck",
        "camion",
        "transport",
        "логист",
        "доставка",
        "перевоз",
        "cargo",
        "груз",
    ],

    "it": [
        "python",
        "django",
        "developer",
        "program",
        "it",
        "dev",
        "frontend",
        "backend",
        "fullstack",
        "neoversity",
        "ai",
    ],

    "jobs": [
        "работ",
        "vacanc",
        "job",
        "empleo",
        "ваканс",
        "career",
    ],

    "housing": [
        "жиль",
        "аренд",
        "rent",
        "квартир",
        "habitacion",
    ],
}


def classify_chats():

    session = SessionLocal()

    chats = session.query(Chat).all()

    for chat in chats:

        name = chat.name.lower()

        category = "other"

        for key, words in KEYWORDS.items():

            if any(word in name for word in words):
                category = key
                break

        chat.category = category

    session.commit()
    session.close()