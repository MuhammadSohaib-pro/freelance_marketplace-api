from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.auth.dependencies import get_current_user, require_role
from app.modules.jobs import service
from app.modules.jobs.schemas import JobCreate, JobResponse, JobUpdate
from app.modules.users.models import User, UserRole


router = APIRouter(prefix="/api", tags=["jobs"])


@router.post("/jobs", status_code=status.HTTP_201_CREATED, response_model=JobResponse)
def create_job(request: JobCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.client))):
    return service.create_job(db=db, data=request, current_user=current_user)


@router.get("/jobs", response_model=list[JobResponse])
def get_jobs(category: str | None = None, limit: int = Query(10, ge=1, le=100), offset: int = Query(0, ge=0), db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return service.get_jobs(db=db, category=category, limit=limit, offset=offset)


@router.get("/jobs/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return service.get_job_by_id(db=db, job_id=job_id)


@router.patch("/jobs/{job_id}", response_model=JobResponse)
def update_job(job_id: int, request: JobUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return service.update_job(db=db, job_id=job_id, data=request, current_user=current_user)


@router.delete("/jobs/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(job_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return service.delete_job(db=db, job_id=job_id, current_user=current_user)

@router.post("/jobs/{job_id}/complete", response_model=JobResponse)
def complete_job(job_id: int, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.client))):
    return service.complete_job(db=db, job_id=job_id, current_user=current_user)
