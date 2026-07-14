import redis

redis_client = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True
)

pubsub = redis_client.pubsub()

pubsub.subscribe("job_updates")

print("Listening for job updates...")

for message in pubsub.listen():

    if message["type"] == "message":

        print(
            "Received:",
            message["data"]
        )