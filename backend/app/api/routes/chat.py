from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.schemas.chat import MessageCreate, MessageResponse, RoomCreate, RoomResponse
from app.services.chat_service import get_messages, save_user_message
from app.services.room_service import create_new_room, get_all_rooms


router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/rooms", response_model=RoomResponse)
def create_room(payload: RoomCreate, db: Session = Depends(get_db), _: dict = Depends(get_current_user)):
    return create_new_room(db, payload.name)


@router.get("/rooms", response_model=list[RoomResponse])
def list_rooms(db: Session = Depends(get_db), _: dict = Depends(get_current_user)):
    return get_all_rooms(db)


@router.get("/rooms/{room_id}/messages", response_model=list[MessageResponse])
def room_messages(room_id: int, db: Session = Depends(get_db), _: dict = Depends(get_current_user)):
    return get_messages(db, room_id)


@router.post("/messages", response_model=MessageResponse)
def create_message(payload: MessageCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return save_user_message(db, payload.room_id, user.id, payload.content)