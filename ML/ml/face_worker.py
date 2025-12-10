import time
import json
import redis
from face_match import compare_faces
from liveness import check_liveness

r = redis.Redis(host="localhost", port=6379, db=0)

print("🤖 Face & Liveness Worker Started...")

while True:
    task = r.lpop("face_queue")

    if task:
        task = json.loads(task)

        print(f"🧑‍💻 Face Task Received: {task['id']}")

        face_score = compare_faces(task["doc_front"], task["selfie"])
        live_score = check_liveness(task["selfie"])

        output = {
            "id": task["id"],
            "face_similarity": face_score,
            "liveness_score": live_score
        }

        r.rpush("face_results", json.dumps(output))

        print("✔ Face & Liveness Done:", output)

    time.sleep(1)
