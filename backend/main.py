from fastapi import FastAPI, Depends
from pydantic import BaseModel
from backend.database import get_db

app = FastAPI()


class JobCreate(BaseModel):
    language: str
    source_code: str


jobs = []


@app.get("/")
def root():
    return {"message": "AI Code Execution Engine"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/jobs")
def create_job(job: JobCreate):

    jobs.append(job)

    return {
        "message": "Job created",
        "job": job
    }


@app.get("/jobs")
def get_jobs():

    return jobs


@app.get("/db-test")
def db_test(db = Depends(get_db)):

    return {
        "database": db
    }