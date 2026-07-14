from worker.celery_app import celery_app
from backend.redis_client import redis_client
from backend.pubsub import publish_message

import time
import json

FAILED_QUEUE = "failed_jobs"


@celery_app.task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    max_retries=3
)
def fake_job(self):

    try:

        print("Job Started")

        publish_message(
            "job_updates",
            json.dumps({
                "status": "queued"
            })
        )

        time.sleep(1)

        publish_message(
            "job_updates",
            json.dumps({
                "status": "preparing sandbox"
            })
        )

        time.sleep(1)

        publish_message(
            "job_updates",
            json.dumps({
                "status": "running"
            })
        )

        time.sleep(2)

        publish_message(
            "job_updates",
            json.dumps({
                "status": "collecting output"
            })
        )

        time.sleep(1)

        print("Job Finished")

        publish_message(
            "job_updates",
            json.dumps({
                "status": "completed"
            })
        )

        return "Completed"

    except Exception as e:

        failed_job = {
            "task_id": self.request.id,
            "error": str(e)
        }

        redis_client.lpush(
            FAILED_QUEUE,
            json.dumps(failed_job)
        )

        raise