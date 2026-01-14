from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
Database_url = "postgresql://postgres:postgres@db:5432/tickets"
engine = create_engine(Database_url, echo = True)

SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush = False,
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()