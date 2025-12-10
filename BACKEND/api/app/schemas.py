# api/app/schemas.py
from pydantic import BaseModel
from typing import Optional, Dict, Any

class SubmissionOut(BaseModel):
    id: str
    name: str
    document_type: str
    front_image: str
    back_image: Optional[str]
    selfie_image: str
    status: str
    ocr_result: Optional[Dict[str, Any]] = None
    face_similarity: Optional[float] = None
    liveness_score: Optional[float] = None
    final_decision: Optional[str] = None

    class Config:
        orm_mode = True

class WorkerResult(BaseModel):
    id: str
    ocr: Dict[str, Any]
    face_similarity: float
    liveness_score: float
    decision: str


