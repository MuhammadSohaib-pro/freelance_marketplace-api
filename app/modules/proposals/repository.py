from sqlalchemy.orm import Session
from sqlalchemy import select, update
from app.modules.proposals.models import Proposal, ProposalStatus


def create(db: Session, proposal: Proposal) -> Proposal:
    db.add(proposal)
    db.flush()
    db.refresh(proposal)
    return proposal


def get_by_id(db: Session, proposal_id: int):
    return db.execute(select(Proposal).where(Proposal.id == proposal_id)).scalars().first()


def get_by_job_and_user(db: Session, job_id: int, user_id: int):
    return db.execute(select(Proposal).where(Proposal.job_id == job_id, Proposal.user_id == user_id)).scalars().first()


def list_by_job(db: Session, job_id: int):
    return db.execute(select(Proposal).where(Proposal.job_id == job_id).order_by(Proposal.created_at.desc())).scalars().all()


def list_by_user(db: Session, user_id: int):
    return db.execute(select(Proposal).where(Proposal.user_id == user_id).order_by(Proposal.created_at.desc())).scalars().all()

def reject_other_pending(db: Session, job_id: int, proposal_id: int):
    db.execute(update(Proposal).where(Proposal.job_id == job_id, Proposal.status == ProposalStatus.pending, Proposal.id != proposal_id).values(status= ProposalStatus.rejected))
