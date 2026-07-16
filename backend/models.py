

from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import relationship

from sqlalchemy import (Column, DateTime, Integer, String, ForeignKey,Text)

from datetime import datetime


Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String(100),
        unique=True,
        index=True,
        nullable=False
    )

    email = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )

    hashed_password = Column(
        String,
        nullable=False
    )

    jobs = relationship(
        "Job",
        back_populates="user"
    )

class Job(Base):
    __tablename__ = "jobs" 
    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey('users.id'))
    language = Column(String(50))

    source_code = Column(Text)

    user = relationship(
        "User",
        back_populates="jobs"
    )
    executions = relationship(
        "Execution",
        back_populates="job"
    )



class Execution(Base):
    __tablename__ = "executions"

    id = Column(Integer, primary_key=True)

    job_id = Column(Integer, ForeignKey("jobs.id"))

    container_id = Column(String(100))

    stdout = Column(Text)

    stderr = Column(Text)

    runtime = Column(String(50))

    exit_code = Column(Integer)

    status = Column(String(30))

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    job = relationship(
        "Job",
        back_populates="executions"
    )
