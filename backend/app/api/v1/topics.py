import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.enums import TopicDifficulty
from app.models.user import User
from app.schemas.topic import TopicCreate, TopicUpdate, TopicResponse
from app.services.topic_service import (
    create_new_topic,
    get_topic_or_404,
    list_all_topics,
    update_existing_topic,
    delete_existing_topic,
    TopicError,
    TopicNotFoundError,
)

router = APIRouter(prefix="/api/v1/topics", tags=["topics"])


@router.post("", response_model=TopicResponse, status_code=status.HTTP_201_CREATED)
def create_topic_route(
    payload: TopicCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return create_new_topic(db, **payload.model_dump())
    except TopicError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=list[TopicResponse])
def list_topics_route(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    category_id: uuid.UUID | None = None,
    difficulty: TopicDifficulty | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
):
    items, _total = list_all_topics(db, skip, limit, category_id, difficulty, search)
    return items


@router.get("/{topic_id}", response_model=TopicResponse)
def get_topic_route(topic_id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        return get_topic_or_404(db, topic_id)
    except TopicNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{topic_id}", response_model=TopicResponse)
def update_topic_route(
    topic_id: uuid.UUID,
    payload: TopicUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return update_existing_topic(db, topic_id, **payload.model_dump())
    except TopicNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except TopicError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{topic_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_topic_route(
    topic_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        delete_existing_topic(db, topic_id)
    except TopicNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
