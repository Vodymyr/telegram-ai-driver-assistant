from sqlalchemy import Column, Integer, String

from app.database.base import Base


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True)

    name = Column(String(300), unique=True)

    enabled = Column(Integer, default=1)

    category = Column(String(50))