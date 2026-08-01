import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.flashcard_progress import FlashcardProgress
from app.models.enums import FlashcardStatus


def get_progress(db: Session, user_id: uuid.UUID, flashcard_id: uuid.UUID) -> FlashcardProgress | None:
    query = select(FlashcardProgress).where(
        FlashcardProgress.user_id == user_id,
        FlashcardProgress.flashcard_id == flashcard_id,
    )
    return db.execute(query).scalar_one_or_none()


def list_progress_for_user_by_topic_cards(
    db: Session, user_id: uuid.UUID, flashcard_ids: list[uuid.UUID]
) -> dict[uuid.UUID, FlashcardStatus]:
    if not flashcard_ids:
        return {}
    query = select(FlashcardProgress).where(
        FlashcardProgress.user_id == user_id,
        FlashcardProgress.flashcard_id.in_(flashcard_ids),
    )
    records = db.execute(query).scalars().all()
    return {r.flashcard_id: r.status for r in records}


def upsert_progress(
    db: Session, user_id: uuid.UUID, flashcard_id: uuid.UUID, status: FlashcardStatus
) -> FlashcardProgress:
    existing = get_progress(db, user_id, flashcard_id)
    if existing is not None:
        existing.status = status
        db.commit()
        db.refresh(existing)
        return existing

    record = FlashcardProgress(user_id=user_id, flashcard_id=flashcard_id, status=status)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
