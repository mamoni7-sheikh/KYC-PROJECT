# api/app/routes.py
from fastapi import APIRouter, Depends, UploadFile, File, Form
import redis, json, os
from .db import SessionLocal
from . import crud
from .schemas import SubmissionOut, WorkerResult

router = APIRouter()
r = redis.Redis(host="localhost", port=6379, db=0)

UPLOAD_DIR = "api/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --------------------------
# 1. USER SUBMITS KYC
# --------------------------
@router.post("/submit")
async def submit_kyc(
    name: str = Form(...),
    id_number: str = Form(...),
    document_type: str = Form(...),
    document_front: UploadFile = File(...),
    document_back: UploadFile = File(...),
    selfie: UploadFile = File(...),
    db=Depends(get_db)
):

    # ---- Save uploaded files ----
    front_path = f"{UPLOAD_DIR}/{id_number}_front.jpg"
    back_path = f"{UPLOAD_DIR}/{id_number}_back.jpg"
    selfie_path = f"{UPLOAD_DIR}/{id_number}_selfie.jpg"

    with open(front_path, "wb") as f:
        f.write(await document_front.read())
    with open(back_path, "wb") as f:
        f.write(await document_back.read())
    with open(selfie_path, "wb") as f:
        f.write(await selfie.read())

    # ---- Store submission in DB ----
    submission = crud.create_submission(
        db,
        {
            "id": id_number,
            "name": name,
            "document_type": document_type,
            "front_image": front_path,
            "back_image": back_path,
            "selfie_image": selfie_path,
        }
    )

    # ---- Queue job for ML worker ----
    job = {
        "id": id_number,
        "doc_front": front_path,
        "doc_back": back_path,
        "selfie": selfie_path,
    }

    r.lpush("kyc_queue", json.dumps(job))

    return {
        "message": "KYC Submitted Successfully",
        "submission_id": id_number
    }


# --------------------------
# 2. WORKER SENDS RESULT
# --------------------------
@router.post("/worker/result")
def worker_result(payload: WorkerResult, db=Depends(get_db)):
    updated = crud.save_worker_result(db, payload.dict())
    return {"message": "Worker result saved", "data": payload}


# --------------------------
# 3. USER CHECKS STATUS
# --------------------------
@router.get("/submission/{sub_id}", response_model=SubmissionOut)
def get_submission(sub_id: str, db=Depends(get_db)):
    sub = crud.get_submission(db, sub_id)
    return sub
