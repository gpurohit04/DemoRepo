from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    full_name: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class JobDescriptionCreate(BaseModel):
    title: str
    description: str
    required_skills: Optional[str] = None
    preferred_skills: Optional[str] = None
    experience_level: Optional[str] = None
    location: Optional[str] = None


class JobDescriptionResponse(BaseModel):
    id: int
    user_id: int
    title: str
    description: str
    required_skills: Optional[str]
    preferred_skills: Optional[str]
    experience_level: Optional[str]
    location: Optional[str]
    is_active: int
    created_at: datetime

    class Config:
        from_attributes = True


class CandidateResponse(BaseModel):
    id: int
    user_id: int
    job_description_id: int
    email: str
    name: Optional[str]
    phone: Optional[str]
    resume_file_path: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class EvaluationResult(BaseModel):
    match_score: float = Field(..., ge=0, le=100)
    matched_skills: List[str]
    missing_skills: List[str]
    summary: str
    recommended_action: str


class CandidateEvaluationResponse(BaseModel):
    id: int
    candidate_id: int
    match_score: float
    matched_skills: Optional[List[str]]
    missing_skills: Optional[List[str]]
    summary: Optional[str]
    recommended_action: Optional[str]
    ai_model_used: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class CandidateWithEvaluation(BaseModel):
    candidate: CandidateResponse
    evaluation: Optional[CandidateEvaluationResponse]
    job_description: JobDescriptionResponse
