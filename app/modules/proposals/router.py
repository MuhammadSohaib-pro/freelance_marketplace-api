from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.auth.dependencies import require_role
from app.modules.proposals import service
from app.modules.proposals.schemas import ProposalCreate, ProposalResponse
from app.modules.users.models import User, UserRole


router = APIRouter(prefix="/api", tags=["proposals"])


@router.post("/jobs/{job_id}/proposals", status_code=status.HTTP_201_CREATED, response_model=ProposalResponse)
def create_proposal(job_id: int, request: ProposalCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.freelancer))):
    return service.create_proposal(db=db, job_id=job_id, data=request, current_user=current_user)


@router.get("/jobs/{job_id}/proposals", response_model=list[ProposalResponse])
def get_job_proposals(job_id: int, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.client))):
    return service.get_job_proposals(db=db, job_id=job_id, current_user=current_user)


@router.get("/proposals/me", response_model=list[ProposalResponse])
def get_my_proposals(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.freelancer))):
    return service.get_my_proposals(db=db, current_user=current_user)

@router.post("/proposals/{proposal_id}/accept", response_model=ProposalResponse)
def accept_proposal(proposal_id:int, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.client))):
    return service.accept_proposal(db=db, proposal_id=proposal_id, current_user=current_user)