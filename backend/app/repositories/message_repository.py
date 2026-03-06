from sqlalchemy.orm import Session

from app.models.message import Message


def create_message(db: Session, room_id: int, content: str, user_id: int | None = None, is_ai: bool = False):
    message = Message(room_id=room_id, user_id=user_id, content=content, is_ai=is_ai)
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def get_room_messages(db: Session, room_id: int, limit: int = 50):
    return (
        db.query(Message)
        .filter(Message.room_id == room_id)
        .order_by(Message.id.desc())
        .limit(limit)
        .all()[::-1]
    )