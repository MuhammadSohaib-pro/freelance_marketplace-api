from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.security import create_access_token, hash_password, verify_password
from app.modules.auth.schemas import LoginRequest, TokenResponse
from app.modules.users.models import User
from app.modules.users.repository import get_by_email, create
from app.modules.users.schemas import UserCreate
from app.core.exceptions import (
    InvalidCredentialsException,
    UserAlreadyExistsException,
)

def register(db: Session, data: UserCreate) -> User:
    email = data.email.strip().lower()
    if get_by_email(db, email):
        raise UserAlreadyExistsException()
    user = User(
        email=email,
        hashed_password= hash_password(data.password),
        role=data.role
    )
    try:
        return create(db, user)
    except IntegrityError:
        db.rollback()
        raise UserAlreadyExistsException()
    
def login(db: Session, data: LoginRequest) -> TokenResponse:
    email = data.email.strip().lower()
    user = get_by_email(db, email)
    if not user or not verify_password(data.password, user.hashed_password):
        raise InvalidCredentialsException()
    access_token = create_access_token({"sub": str(user.id)})
    return TokenResponse(access_token=access_token, token_type="bearer")