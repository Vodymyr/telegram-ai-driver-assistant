from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Opportunity(Base):
    __tablename__ = "opportunities"

    id: Mapped[int] = mapped_column(primary_key=True)

    type: Mapped[str] = mapped_column(String(50))

    priority: Mapped[str] = mapped_column(String(20))

    title: Mapped[str] = mapped_column(String(300))

    company: Mapped[str] = mapped_column(String(300))

    city: Mapped[str] = mapped_column(String(200))

    price: Mapped[str] = mapped_column(String(100))

    contact: Mapped[str] = mapped_column(String(300))

    source: Mapped[str] = mapped_column(String(100))

    description: Mapped[str] = mapped_column(String(2000))