from .auth import router as auth_router
from .job_descriptions import router as job_router
from .candidates import router as candidate_router

__all__ = ["auth_router", "job_router", "candidate_router"]
