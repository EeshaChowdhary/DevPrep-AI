import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.flashcard import Flashcard


def get_flashcard_by_id(db: Session, flashcard_id: uuid.UUID) -> Flashcard | None:
    return db.get(Flashcard, flashcard_id)


def list_flashcards_by_topic(db: Session, topic_id: uuid.UUID) -> list[Flashcard]:
    query = select(Flashcard).where(Flashcard.topic_id == topic_id).order_by(Flashcard.display_order)
    return list(db.execute(query).scalars().all())


def create_flashcard(db: Session, **kwargs) -> Flashcard:
    card = Flashcard(**kwargs)
    db.add(card)
    db.commit()
    db.refresh(card)
    return card


def update_flashcard(db: Session, card: Flashcard, **kwargs) -> Flashcard:
    for key, value in kwargs.items():
        if value is not None:
            setattr(card, key, value)
    db.commit()
    db.refresh(card)
    return card


def delete_flashcard(db: Session, card: Flashcard) -> None:
    db.delete(card)
    db.commit()
