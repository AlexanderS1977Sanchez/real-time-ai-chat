from sqlalchemy.orm import Session

from app.models.room import Room


def create_room(db: Session, name: str):
    room = Room(name=name)
    db.add(room)
    db.commit()
    db.refresh(room)
    return room


def get_room_by_id(db: Session, room_id: int):
    return db.query(Room).filter(Room.id == room_id).first()


def get_room_by_name(db: Session, name: str):
    return db.query(Room).filter(Room.name == name).first()


def list_rooms(db: Session):
    return db.query(Room).order_by(Room.id.asc()).all()