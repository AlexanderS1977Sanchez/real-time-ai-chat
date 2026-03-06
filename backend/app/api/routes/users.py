from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.repositories.user_repository import list_users
from app.schemas.user import UserResponse


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
def me(user=Depends(get_current_user)):
    return user


@router.get("/", response_model=list[UserResponse])
def users(db: Session = Depends(get_db), _: dict = Depends(get_current_user)):
    return list_users(db)