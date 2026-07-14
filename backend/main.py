from fastapi import FastAPI, Depends, Request
from pydantic import BaseModel,Field
from backend.database import get_db
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware
import time
from worker.tasks import fake_job
from backend.executor import (execute_python , execute_javascript )
from backend.cleanup import cleanup_temp_files
from backend.cleanup_scheduler import periodic_cleanup
import threading
from fastapi.middleware.cors import CORSMiddleware
from fastapi import WebSocket
import asyncio
import redis



app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

limiter = Limiter(key_func=get_remote_address)


@app.on_event("startup")
def startup_cleanup():

    removed = cleanup_temp_files()

    print(
        f"Startup cleanup removed {removed} stale files"
    )

    thread = threading.Thread(
        target=periodic_cleanup,
        daemon=True
    )

    thread.start()


app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)
@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.time()

    print(f"Incoming Request: {request.method} {request.url.path}")

    try:

        response = await call_next(request)

        process_time = time.time() - start_time

        print(
            f"Completed: {request.method} {request.url.path} "
            f"Status={response.status_code} "
            f"Time={process_time:.4f}s"
        )

        return response

    except Exception as e:

        process_time = time.time() - start_time

        print(
            f"ERROR: {request.method} {request.url.path} "
            f"Exception={str(e)} "
            f"Time={process_time:.4f}s"
        )

        raise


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

@app.post("/run-job")
def run_job():

    task = fake_job.delay()

    return {
        "task_id": task.id,
        "status": "queued"
    }

class ExecuteRequest(BaseModel):

    code: str
    stdin: str = ""

@app.post("/execute")
def execute(request: ExecuteRequest):

    return execute_python(
        request.code,
        request.stdin
    )
    
@app.post("/execute-js")
def execute_js(request: ExecuteRequest):

    return execute_javascript(
        request.code,
        request.stdin
    )

@app.post("/cleanup")
def cleanup():

    removed = cleanup_temp_files()

    return {
        "removed_files": removed
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    redis_client = redis.Redis(
        host="redis",
        port=6379,
        decode_responses=True
    )

    pubsub = redis_client.pubsub()

    pubsub.subscribe("job_updates")

    while True:

        message = pubsub.get_message()

        if message and message["type"] == "message":

            await websocket.send_text(
                message["data"]
            )

        await asyncio.sleep(0.1)