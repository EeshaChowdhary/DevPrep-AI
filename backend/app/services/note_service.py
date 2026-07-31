import uuid

from sqlalchemy.orm import Session

from app.models.note import Note
from app.repositories.note_repo import (
    get_note_by_id,
    list_notes_by_topic,
    create_note,
    update_note,
    delete_note,
)
from app.repositories.topic_repo import get_topic_by_id


class NoteError(Exception):
    pass


class NoteNotFoundError(NoteError):
    pass


def create_new_note(
    db: Session,
    topic_id: uuid.UUID,
    title: str,
    content: str,
    summary: str | None = None,
    reading_time: int = 0,
) -> Note:
    if get_topic_by_id(db, topic_id) is None:
        raise NoteError("Topic does not exist")

    return create_note(
        db,
        topic_id=topic_id,
        title=title,
        summary=summary,
        content=content,
        reading_time=reading_time,
    )


def get_note_or_404(db: Session, note_id: uuid.UUID) -> Note:
    note = get_note_by_id(db, note_id)
    if note is None:
        raise NoteNotFoundError("Note not found")
    return note


def list_notes_for_topic(db: Session, topic_id: uuid.UUID) -> list[Note]:
    if get_topic_by_id(db, topic_id) is None:
        raise NoteError("Topic does not exist")
    return list_notes_by_topic(db, topic_id)


def update_existing_note(db: Session, note_id: uuid.UUID, **kwargs) -> Note:
    note = get_note_or_404(db, note_id)
    return update_note(db, note, **kwargs)


def delete_existing_note(db: Session, note_id: uuid.UUID) -> None:
    note = get_note_or_404(db, note_id)
    delete_note(db, note)
