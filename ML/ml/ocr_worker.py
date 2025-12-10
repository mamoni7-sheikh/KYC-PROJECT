import time
import json
import redis
from ocr import run_ocr

r = redis.Redis(host="localhost", port=6379, db=0)

print("🔄 OCR Worker Started...")

while True:
    task = r.lpop("ocr_queue")

    if task:
        task = json.loads(task)

        print(f"📄 OCR Task Received: {task['id']}")

        ocr_result = run_ocr(task["doc_front"])

        output = {
            "id": task["id"],
            "ocr": ocr_result
        }

        # Push result to face queue to be merged later
        r.rpush("ocr_results", json.dumps(output))
        print("✔ OCR Done:", output)

    time.sleep(1)
