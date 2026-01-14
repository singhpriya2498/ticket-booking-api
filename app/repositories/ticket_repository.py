from sqlalchemy.exc import NoResultFound
from app.models.models import Event

def get_event_for_update(db, event_id: int):
    try:
        return (
            db.query(Event)
            .filter(Event.id == event_id)
            .with_for_update()
            .one()
        )
    except NoResultFound:
        return None
