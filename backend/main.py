from fastapi import FastAPI, Depends, HTTPException, Request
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
from backend.models import (
    User,
    Job,
    Execution
)
from backend.auth import (
    hash_password,
    verify_password,
    create_access_token,
    verify_token
)
from fastapi import Header
from backend.ai.provider import get_ai_provider
from datetime import datetime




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
class RegisterRequest(BaseModel):

    username: str

    email: str

    password: str
class LoginRequest(BaseModel):

    username: str

    password: str

class AIExplainRequest(BaseModel):

    code: str

    language: str

    error: str

class AIReviewRequest(BaseModel):

    code: str

    language: str

@app.post("/register")
def register(
    user: RegisterRequest,
    db=Depends(get_db)
):

    existing = db.query(User).filter(
        (User.username == user.username) |
        (User.email == user.email)
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Username or email already exists"
        )

    hashed = hash_password(
        user.password
    )

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email
    }

class AIComplexityRequest(BaseModel):

    code: str

    language: str

@app.post("/login")
def login(
    credentials: LoginRequest,
    db=Depends(get_db)
):

    user = db.query(User).filter(
        User.username == credentials.username
    ).first()

    
    if not user:

        raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )


    result = verify_password(
        credentials.password,
        user.hashed_password
    )

    if not result:

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token(
        {
            "sub": user.username
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
@app.post("/logout")
def logout():

    return {
        "message": "Logout successful. Delete the token on the client."
    }

@app.get("/profile")
def profile(
    authorization: str = Header(...)
):

    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = verify_token(token)

    return {
        "message": "Authenticated",
        "user": payload
    }

@app.get("/dashboard")
def dashboard(
    authorization: str = Header(...),
    db=Depends(get_db)
):

    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = verify_token(token)

    user = db.query(User).filter(
        User.username == payload["sub"]
    ).first()

    return {
        "username": user.username,
        "email": user.email,
        "total_jobs": len(user.jobs)
    }

@app.get("/history")
def history(
    authorization: str = Header(...),
    db=Depends(get_db)
):

    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = verify_token(token)

    user = db.query(User).filter(
        User.username == payload["sub"]
    ).first()

    history = []

    for job in user.jobs:

        history.append(
            {
                "job_id": job.id,
                "language": job.language,
                "source_code": job.source_code
            }
        )

    return {
        "history": history
    }

@app.post("/ai/explain-error")
def explain_error(
    request: AIExplainRequest
):

    ai = get_ai_provider()

    return ai.explain_error(
        request.code,
        request.language,
        request.error
    )

@app.post("/ai/review")
def review_code(
    request: AIReviewRequest
):

    ai = get_ai_provider()

    return ai.review_code(
        request.code,
        request.language
    )

@app.post("/ai/complexity")
def analyze_complexity(
    request: AIComplexityRequest
):

    ai = get_ai_provider()

    return ai.analyze_complexity(
        request.code,
        request.language
    )

@app.post("/execute")
def execute(
    request: ExecuteRequest,
    db=Depends(get_db)
):

    result = execute_python(
        request.code,
        request.stdin
    )

    ai_analysis = None

    if result.get("stderr"):

        try:

            ai = get_ai_provider()

            ai_analysis = ai.explain_error(
                request.code,
                "Python",
                result["stderr"]
            )

        except Exception:

            ai_analysis = {
                "available": False,
                "message": "AI analysis unavailable."
            }

    result["ai_analysis"] = ai_analysis

    job = Job(
        user_id=1,
        language="Python",
        source_code=request.code
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    execution = Execution(
        job_id=job.id,
        container_id="local",
        stdout=result["stdout"],
        stderr=result["stderr"],
        runtime=str(result["runtime"]),
        exit_code=result["exit_code"],
        status=result["status"],
        created_at=datetime.utcnow().isoformat()
    )

    db.add(execution)
    db.commit()

    return result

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