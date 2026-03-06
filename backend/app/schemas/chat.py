from datetime import datetime
from pydantic import BaseModel


class RoomCreate(BaseModel):
    name: str


class RoomResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

    model_config = {"from_attributes": True}


class MessageCreate(BaseModel):
    room_id: int
    content: str


class MessageResponse(BaseModel):
    id: int
    room_id: int
    user_id: int | None
    content: str
    is_ai: bool
    created_at: datetime

    model_config = {"from_attributes": True}