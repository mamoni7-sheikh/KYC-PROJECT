# api/app/crud.py
from sqlalchemy.orm import Session
from .models import Submission
from typing import Dict, Any, Optional

def create_submission(db: Session, data: Dict[str, Any]) -> Submission:
    """
    data must include at least:
      id, name, document_type, front_image, back_image, selfie_image
    """
    sub = Submission(
        id=data["id"],
        name=data.get("name", ""),
        document_type=data.get("document_type", ""),
        front_image=data.get("front_image"),
        back_image=data.get("back_image"),
        selfie_image=data.get("selfie_image"),
        status="PENDING",
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return sub

def get_submission(db: Session, sub_id: str) -> Optional[Submission]:
    return db.query(Submission).filter(Submission.id == sub_id).first()

def save_worker_result(db: Session, payload: Dict[str, Any]) -> Optional[Submission]:
    """
    Payload comes from worker: { id, ocr, face_similarity, liveness_score, decision }
    This updates the Submission row and sets status/final_decision.
    """
    sub_id = payload["id"]
    sub = db.query(Submission).filter(Submission.id == sub_id).first()
    if not sub:
        return None

    # Update fields
    sub.ocr_result = payload.get("ocr")
    try:
        sub.face_similarity = float(payload.get("face_similarity", 0.0))
    except:
        sub.face_similarity = None
    try:
        sub.liveness_score = float(payload.get("liveness_score", 0.0))
    except:
        sub.liveness_score = None

    # Use worker's decision if provided, otherwise compute
    decision = payload.get("decision")
    if not decision:
        # default decision logic (can be tuned)
        if (sub.face_similarity or 0) > 0.5 and (sub.liveness_score or 0) > 0.5:
            decision = "APPROVED"
        else:
            decision = "REJECTED"

    sub.final_decision = decision
    sub.status = "DONE"

    db.add(sub)
    db.commit()
    db.refresh(sub)
    return sub

