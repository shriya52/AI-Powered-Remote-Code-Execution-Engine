from worker.celery_app import celery_app
import time


@celery_app.task
def fake_job():

    print("Job Started")

    time.sleep(5)

    print("Job Finished")

    return "Completed"