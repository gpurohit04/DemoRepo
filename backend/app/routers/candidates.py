from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
import os
import shutil
from datetime import datetime

from ..database import get_db
from ..models.user import User
from ..models.job_description import JobDescription
from ..models.candidate import Candidate
from ..models.candidate_evaluation import CandidateEvaluation
from ..schemas import (
    CandidateResponse,
    CandidateEvaluationResponse,
    CandidateWithEvaluation,
    JobDescriptionResponse
)
from ..services.auth import get_current_user
from ..services.resume_parser import parse_resume, clean_text
from ..services.ai_service import analyze_resume, analyze_resume_local
from ..config import settings

router = APIRouter(prefix="/candidates", tags=["candidates"])


@router.post("/upload", response_model=CandidateWithEvaluation, status_code=status.HTTP_201_CREATED)
async def upload_resume(
    file: UploadFile = File(...),
    job_description_id: int = Form(...),
    candidate_email: str = Form(...),
    candidate_name: Optional[str] = Form(None),
    candidate_phone: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = db.query(JobDescription).filter(
        JobDescription.id == job_description_id,
        JobDescription.user_id == current_user.id
    ).first()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job description not found"
        )

    file_extension = os.path.splitext(file.filename)[1].lower().replace(".", "")
    if file_extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(settings.ALLOWED_EXTENSIONS)}"
        )

    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"{timestamp}_{candidate_email.replace('@', '_at_')}.{file_extension}"
    file_path = os.path.join(settings.UPLOAD_DIR, safe_filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        resume_text = parse_resume(file_path)
        resume_text = clean_text(resume_text)
    except Exception as e:
        os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to parse resume: {str(e)}"
        )

    new_candidate = Candidate(
        user_id=current_user.id,
        job_description_id=job_description_id,
        email=candidate_email,
        name=candidate_name,
        phone=candidate_phone,
        resume_file_path=file_path,
        resume_text=resume_text,
        status="pending"
    )

    db.add(new_candidate)
    db.commit()
    db.refresh(new_candidate)

    try:
        if settings.LOCAL_MODEL_ENABLED:
            evaluation_result = analyze_resume_local(resume_text, job.description)
            model_used = f"local:{settings.LOCAL_MODEL_NAME}"
        else:
            evaluation_result = analyze_resume(resume_text, job.description)
            model_used = settings.OPENAI_MODEL

        new_evaluation = CandidateEvaluation(
            candidate_id=new_candidate.id,
            match_score=evaluation_result.match_score,
            matched_skills=evaluation_result.matched_skills,
            missing_skills=evaluation_result.missing_skills,
            summary=evaluation_result.summary,
            recommended_action=evaluation_result.recommended_action,
            ai_model_used=model_used
        )

        db.add(new_evaluation)

        if evaluation_result.match_score >= 70:
            new_candidate.status = "shortlisted"
        elif evaluation_result.match_score >= 50:
            new_candidate.status = "under_review"
        else:
            new_candidate.status = "rejected"

        db.commit()
        db.refresh(new_evaluation)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to analyze resume: {str(e)}"
        )

    return {
        "candidate": new_candidate,
        "evaluation": new_evaluation,
        "job_description": job
    }


@router.get("/", response_model=List[CandidateWithEvaluation])
def list_candidates(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    job_description_id: Optional[int] = None,
    status_filter: Optional[str] = None
):
    query = db.query(Candidate).filter(Candidate.user_id == current_user.id)

    if job_description_id:
        query = query.filter(Candidate.job_description_id == job_description_id)

    if status_filter:
        query = query.filter(Candidate.status == status_filter)

    candidates = query.order_by(Candidate.created_at.desc()).all()

    result = []
    for candidate in candidates:
        evaluation = db.query(CandidateEvaluation).filter(
            CandidateEvaluation.candidate_id == candidate.id
        ).first()

        job = db.query(JobDescription).filter(
            JobDescription.id == candidate.job_description_id
        ).first()

        result.append({
            "candidate": candidate,
            "evaluation": evaluation,
            "job_description": job
        })

    return result


@router.get("/{candidate_id}", response_model=CandidateWithEvaluation)
def get_candidate(
    candidate_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    candidate = db.query(Candidate).filter(
        Candidate.id == candidate_id,
        Candidate.user_id == current_user.id
    ).first()

    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found"
        )

    evaluation = db.query(CandidateEvaluation).filter(
        CandidateEvaluation.candidate_id == candidate.id
    ).first()

    job = db.query(JobDescription).filter(
        JobDescription.id == candidate.job_description_id
    ).first()

    return {
        "candidate": candidate,
        "evaluation": evaluation,
        "job_description": job
    }
