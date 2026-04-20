from sqlalchemy import Column, Integer, Float, Text, JSON, DateTime, ForeignKey
from sqlalchemy.sql import func
from ..database import Base


class CandidateEvaluation(Base):
    __tablename__ = "candidate_evaluations"

    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=False)
    match_score = Column(Float, nullable=False)
    matched_skills = Column(JSON, nullable=True)
    missing_skills = Column(JSON, nullable=True)
    summary = Column(Text, nullable=True)
    recommended_action = Column(String, nullable=True)
    ai_model_used = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
