# api/app/models.py
from sqlalchemy import Column, String, JSON, Float
from .db import Base

class Submission(Base):
    __tablename__ = "submissions"

    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    document_type = Column(String)

    # File paths (stored under api/uploads/)
    front_image = Column(String)
    back_image = Column(String)
    selfie_image = Column(String)

    # Processing status: PENDING / PROCESSING / DONE
    status = Column(String, default="PENDING")

    # Worker results
    ocr_result = Column(JSON, nullable=True)
    face_similarity = Column(Float, nullable=True)
    liveness_score = Column(Float, nullable=True)

    # final decision: APPROVED / REJECTED
    final_decision = Column(String, nullable=True)
