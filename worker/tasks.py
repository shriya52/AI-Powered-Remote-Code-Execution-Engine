from worker.celery_app import celery_app
import time


@celery_app.task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    max_retries=3
)
def fake_job(self):

    print("Job Started")

    time.sleep(5)

    print("Job Finished")

    return "Completed"