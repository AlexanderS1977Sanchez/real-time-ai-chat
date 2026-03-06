from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.message_repository import create_message, get_room_messages
from app.repositories.room_repository import get_room_by_id


def save_user_message(db: Session, room_id: int, user_id: int, content: str):
    room = get_room_by_id(db, room_id)
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    return create_message(db, room_id=room_id, user_id=user_id, content=content, is_ai=False)


def save_ai_message(db: Session, room_id: int, content: str):
    room = get_room_by_id(db, room_id)
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    return create_message(db, room_id=room_id, user_id=None, content=content, is_ai=True)


def get_messages(db: Session, room_id: int):
    return get_room_messages(db, room_id)