import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.note import Note


def get_note_by_id(db: Session, note_id: uuid.UUID) -> Note | None:
    return db.get(Note, note_id)


def list_notes_by_topic(db: Session, topic_id: uuid.UUID) -> list[Note]:
    query = select(Note).where(Note.topic_id == topic_id).order_by(Note.created_at)
    return list(db.execute(query).scalars().all())


def create_note(db: Session, **kwargs) -> Note:
    note = Note(**kwargs)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


def update_note(db: Session, note: Note, **kwargs) -> Note:
    for key, value in kwargs.items():
        if value is not None:
            setattr(note, key, value)
    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, note: Note) -> None:
    db.delete(note)
    db.commit()
