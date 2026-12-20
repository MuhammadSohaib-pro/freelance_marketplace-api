from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.exceptions import (
    ForbiddenException,
    JobNotFoundException,
    JobNotOpenException,
    ProposalAlreadyExistsException
)
from app.modules.jobs import repository as job_repository
from app.modules.jobs.models import JobStatus
from app.modules.proposals import repository
from app.modules.proposals.schemas import ProposalCreate
from app.modules.proposals.models import Proposal
from app.modules.users.models import User


def create_proposal(db: Session, job_id: int, data: ProposalCreate, current_user: User) -> Proposal:
    job = job_repository.get_by_id(db=db, id=job_id)
    if job is None:
        raise JobNotFoundException()
    if job.status != JobStatus.open:
        raise JobNotOpenException()
    proposal_check = repository.get_by_job_and_user(
        db=db, job_id=job_id, user_id=current_user.id)
    if proposal_check:
        raise ProposalAlreadyExistsException()
    proposal = Proposal(
        user_id=current_user.id,
        job_id=job_id,
        cover_letter=data.cover_letter,
    )

    try:
        repository.create(db, proposal)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ProposalAlreadyExistsException()
    return proposal


def get_job_proposals(db: Session, job_id: int, current_user: User) -> list[Proposal]:
    job = job_repository.get_by_id(db=db, id=job_id)
    if job is None:
        raise JobNotFoundException()
    if job.user_id != current_user.id:
        raise ForbiddenException()
    return repository.list_by_job(db, job_id)


def get_my_proposals(db: Session, current_user: User) -> list[Proposal]:
    return repository.list_by_user(db, current_user.id)