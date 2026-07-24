from app.database.database import SessionLocal
from app.models.opportunity import Opportunity


def save_opportunities(items: list[dict]) -> None:
    session = SessionLocal()

    try:
        for item in items:

            existing = (
                session.query(Opportunity)
                .filter_by(
                    type=item.get("type", ""),
                    title=item.get("title", ""),
                    contact=item.get("contact", ""),
                )
                .first()
            )

            if existing:
                print(f"Skipped duplicate: {item.get('title')}")
                continue

            opportunity = Opportunity(
                type=item.get("type", ""),
                priority=item.get("priority", ""),
                title=item.get("title", ""),
                company=item.get("company", ""),
                city=item.get("city", ""),
                price=item.get("price", ""),
                contact=item.get("contact", ""),
                source=item.get("source", ""),
                description=item.get("description", ""),
            )

            session.add(opportunity)

        session.commit()

    finally:
        session.close()