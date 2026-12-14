from fastapi import Depends, status
from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.modules.auth import schemas, service
from app.modules.users.schemas import UserCreate, UserResponse
from app.modules.users.schemas import UserResponse


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", status_code= status.HTTP_201_CREATED, response_model=UserResponse)
def register_user(request: UserCreate, db: Session = Depends(get_db)):
    return service.register(db=db, data=request)

@router.post("/login", status_code= status.HTTP_200_OK)
def login(request: schemas.LoginRequest, db: Session = Depends(get_db)):
    return  service.login(db=db, data=request)