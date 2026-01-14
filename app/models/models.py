from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable = False)
    total_seats = Column(Integer, nullable = False)
    available_seats = Column(Integer, nullable = False)

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key= True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable = False)
    user_id = Column(String, nullable=False)