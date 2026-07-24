from app.database.base import Base
from app.database.database import engine
from app.models.processed_message import ProcessedMessage
from app.models.opportunity import Opportunity


def init_db():
    Base.metadata.create_all(bind=engine)