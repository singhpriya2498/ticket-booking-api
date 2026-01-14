from sqlalchemy.orm import Session
from app.models import Event, Booking


class SoldOutException(Exception):
    pass


def book_ticket(db: Session, event_id: int, user_id: str):
    event = (
        db.query(Event)
        .filter(Event.id == event_id)
        .with_for_update()
        .first()
    )

    if not event:
        raise ValueError("Event not found")

    if event.available_seats <= 0:
        raise SoldOutException()

 
    event.available_seats -= 1
    booking = Booking(event_id=event_id, user_id=user_id)

    db.add(booking)
    db.commit()
    return booking
