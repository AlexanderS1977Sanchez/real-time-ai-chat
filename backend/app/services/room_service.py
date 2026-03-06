from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.room_repository import create_room, get_room_by_name, list_rooms


def create_new_room(db: Session, name: str):
    if get_room_by_name(db, name):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Room already exists")
    return create_room(db, name)


def get_all_rooms(db: Session):
    return list_rooms(db)