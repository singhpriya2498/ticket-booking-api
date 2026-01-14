from fastapi import FastAPI
from app.api.routes import router
from app.models.models import Base
from app.db.session import engine
import time
import sqlalchemy.exc

app = FastAPI()


from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    retries = 5
    while retries > 0:
        try:
            Base.metadata.create_all(bind=engine)
            print("Database connected and tables created")
            break
        except sqlalchemy.exc.OperationalError:
            print("Database not ready, retrying...")
            retries -= 1
            time.sleep(2)
    else:
        raise RuntimeError("Database never became ready")
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router)
