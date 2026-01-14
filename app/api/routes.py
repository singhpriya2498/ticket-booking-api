from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.booking_service import book_ticket, SoldOutException

router = APIRouter()


@router.post("/book")
def book(event_id: int, user_id: str, db: Session = Depends(get_db)):
    try:
        book_ticket(db, event_id, user_id)
        return {"status": "success"}
    except SoldOutException:
        raise HTTPException(status_code=409, detail="Sold out")
