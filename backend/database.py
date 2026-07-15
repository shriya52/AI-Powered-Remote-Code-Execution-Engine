from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.models import Base

DATABASE_URL = "postgresql://postgres:postgres@postgres:5432/executor"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base.metadata.create_all(bind=engine)


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()