import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.flashcard import (
    FlashcardCreate,
    FlashcardUpdate,
    FlashcardResponse,
    FlashcardWithProgress,
    MarkFlashcardStatus,
)
from app.services.flashcard_service import (
    create_new_flashcard,
    get_flashcard_or_404,
    list_flashcards_with_progress,
    update_existing_flashcard,
    delete_existing_flashcard,
    mark_flashcard_status,
    FlashcardError,
    FlashcardNotFoundError,
)

router = APIRouter(prefix="/api/v1/flashcards", tags=["flashcards"])


@router.post("", response_model=FlashcardResponse, status_code=status.HTTP_201_CREATED)
def create_flashcard_route(
    payload: FlashcardCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return create_new_flashcard(db, **payload.model_dump())
    except FlashcardError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=list[FlashcardWithProgress])
def list_flashcards_route(
    topic_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        results = list_flashcards_with_progress(db, topic_id, current_user.id)
    except FlashcardError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    return [
        FlashcardWithProgress(**FlashcardResponse.model_validate(r["card"]).model_dump(), status=r["status"])
        for r in results
    ]


@router.get("/{flashcard_id}", response_model=FlashcardResponse)
def get_flashcard_route(flashcard_id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        return get_flashcard_or_404(db, flashcard_id)
    except FlashcardNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{flashcard_id}", response_model=FlashcardResponse)
def update_flashcard_route(
    flashcard_id: uuid.UUID,
    payload: FlashcardUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return update_existing_flashcard(db, flashcard_id, **payload.model_dump())
    except FlashcardNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.delete("/{flashcard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_flashcard_route(
    flashcard_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        delete_existing_flashcard(db, flashcard_id)
    except FlashcardNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{flashcard_id}/status", response_model=FlashcardResponse)
def mark_flashcard_status_route(
    flashcard_id: uuid.UUID,
    payload: MarkFlashcardStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        mark_flashcard_status(db, current_user.id, flashcard_id, payload.status)
        return get_flashcard_or_404(db, flashcard_id)
    except FlashcardNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
