import uuid

from sqlalchemy.orm import Session

from app.models.flashcard import Flashcard
from app.models.enums import FlashcardStatus
from app.repositories.flashcard_repo import (
    get_flashcard_by_id,
    list_flashcards_by_topic,
    create_flashcard,
    update_flashcard,
    delete_flashcard,
)
from app.repositories.flashcard_progress_repo import (
    list_progress_for_user_by_topic_cards,
    upsert_progress,
)
from app.repositories.topic_repo import get_topic_by_id


class FlashcardError(Exception):
    pass


class FlashcardNotFoundError(FlashcardError):
    pass


def create_new_flashcard(
    db: Session,
    topic_id: uuid.UUID,
    question: str,
    answer: str,
    difficulty=None,
    hint: str | None = None,
    display_order: int = 0,
) -> Flashcard:
    if get_topic_by_id(db, topic_id) is None:
        raise FlashcardError("Topic does not exist")

    return create_flashcard(
        db,
        topic_id=topic_id,
        question=question,
        answer=answer,
        difficulty=difficulty,
        hint=hint,
        display_order=display_order,
    )


def get_flashcard_or_404(db: Session, flashcard_id: uuid.UUID) -> Flashcard:
    card = get_flashcard_by_id(db, flashcard_id)
    if card is None:
        raise FlashcardNotFoundError("Flashcard not found")
    return card


def list_flashcards_with_progress(db: Session, topic_id: uuid.UUID, user_id: uuid.UUID | None):
    if get_topic_by_id(db, topic_id) is None:
        raise FlashcardError("Topic does not exist")

    cards = list_flashcards_by_topic(db, topic_id)

    if user_id is None:
        return [{"card": card, "status": FlashcardStatus.UNSEEN} for card in cards]

    progress_map = list_progress_for_user_by_topic_cards(db, user_id, [c.id for c in cards])
    return [
        {"card": card, "status": progress_map.get(card.id, FlashcardStatus.UNSEEN)}
        for card in cards
    ]


def update_existing_flashcard(db: Session, flashcard_id: uuid.UUID, **kwargs) -> Flashcard:
    card = get_flashcard_or_404(db, flashcard_id)
    return update_flashcard(db, card, **kwargs)


def delete_existing_flashcard(db: Session, flashcard_id: uuid.UUID) -> None:
    card = get_flashcard_or_404(db, flashcard_id)
    delete_flashcard(db, card)


def mark_flashcard_status(
    db: Session, user_id: uuid.UUID, flashcard_id: uuid.UUID, status: FlashcardStatus
):
    get_flashcard_or_404(db, flashcard_id)
    return upsert_progress(db, user_id, flashcard_id, status)
