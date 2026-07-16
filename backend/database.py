from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
import time

from backend.models import Base


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@postgres:5432/executor"
)


engine = None

for attempt in range(10):

    try:

        engine = create_engine(
            DATABASE_URL
        )

        connection = engine.connect()

        connection.close()

        print("Database connected.")

        break

    except Exception:

        print(
            f"Waiting for database... ({attempt + 1}/10)"
        )

        time.sleep(2)


if engine is None:

    raise Exception(
        "Could not connect to PostgreSQL."
    )


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base.metadata.create_all(
    bind=engine
)


def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()