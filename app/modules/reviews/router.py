from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.auth.dependencies import require_role
from app.modules.reviews import service
from app.modules.reviews.schemas import ReviewCreate, ReviewResponse
from app.modules.users.models import User, UserRole


router = APIRouter(prefix="/api", tags=["reviews"])


@router.post("/jobs/{job_id}/reviews", status_code=status.HTTP_201_CREATED, response_model=ReviewResponse)
def create_review(job_id: int, request: ReviewCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.client))):
    return service.create_review(db=db, job_id=job_id, data=request, current_user=current_user)
