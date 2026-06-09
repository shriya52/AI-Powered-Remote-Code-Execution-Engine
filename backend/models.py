from sqlalchemy.orm import declaratives_base
from sqlalchemy.orm import relationship

from sqlalchemy import (Column, Integer, String, ForeignKey,Text)

Base = declaratives_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(100),unique=True,nullable=False)
    jobs = relationship("Job")
    

class Job(Base):
    __tablename__="jobs" 
    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey('users.id'))
    language = Column(String(50))

    source_code = Column(Text)

    user = relationship("User")



class Execution(Base):
    __tablename__ = "executions"
    id = Column(Integer, primary_key=True)
    job_id = Column(Integer, ForeignKey('jobs.id'))
    container_id = Column(String(100))
    job = relationship("Job")