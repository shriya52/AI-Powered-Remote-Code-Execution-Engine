from fastapi import FastAPI, Depends, Request
from pydantic import BaseModel,Field
from backend.database import get_db
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware

app = FastAPI()
limiter = Limiter(key_func=get_remote_address)

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)


from pydantic import BaseModel, Field

class JobCreate(BaseModel):
    language: str = Field(..., min_length=2, max_length=20)
    source_code: str = Field(..., min_length=1)


jobs = []


@app.get("/")
def root():
    return {"message": "AI Code Execution Engine"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/jobs")
@limiter.limit("20/minute")
def create_job(request: Request, job: JobCreate):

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