from worker.celery_app import celery_app
from backend.redis_client import redis_client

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

        time.sleep(5)

        #raise Exception("Dead Letter Queue Test")

        print("Job Finished")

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