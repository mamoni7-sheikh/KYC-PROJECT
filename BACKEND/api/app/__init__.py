import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
API_PORT = int(os.getenv("API_PORT", 8000))
MINIO_URL = os.getenv("MINIO_URL", "http://localhost:9000")
MINIO_BUCKET = os.getenv("MINIO_BUCKET", "kyc-docs")
API_RESULT_ENDPOINT = os.getenv("API_RESULT_ENDPOINT", f"http://localhost:{API_PORT}/api/worker/result")

# paths to python executables for worker subprocesses (if using one venv, these can point to same python)
DEEPFACE_PY = os.getenv("DEEPFACE_PY", "")  # optional override
OCR_PY = os.getenv("OCR_PY", "")            # optional override
