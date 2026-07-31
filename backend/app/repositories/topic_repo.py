import uuid

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.topic import Topic, TopicCategory
from app.models.enums import TopicDifficulty


def get_category_by_id(db: Session, category_id: uuid.UUID) -> TopicCategory | None:
    return db.get(TopicCategory, category_id)


def get_topic_by_id(db: Session, topic_id: uuid.UUID) -> Topic | None:
    return db.get(Topic, topic_id)


def get_topic_by_slug(db: Session, slug: str) -> Topic | None:
    return db.execute(select(Topic).where(Topic.slug == slug)).scalar_one_or_none()


def list_topics(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    category_id: uuid.UUID | None = None,
    difficulty: TopicDifficulty | None = None,
    search: str | None = None,
) -> tuple[list[Topic], int]:
    query = select(Topic)

    if category_id is not None:
        query = query.where(Topic.category_id == category_id)
    if difficulty is not None:
        query = query.where(Topic.difficulty == difficulty)
    if search:
        query = query.where(Topic.title.ilike(f"%{search}%"))

    total = db.execute(select(func.count()).select_from(query.subquery())).scalar_one()

    query = query.order_by(Topic.display_order).offset(skip).limit(limit)
    items = db.execute(query).scalars().all()

    return list(items), total


def create_topic(db: Session, **kwargs) -> Topic:
    topic = Topic(**kwargs)
    db.add(topic)
    db.commit()
    db.refresh(topic)
    return topic


def update_topic(db: Session, topic: Topic, **kwargs) -> Topic:
    for key, value in kwargs.items():
        if value is not None:
            setattr(topic, key, value)
    db.commit()
    db.refresh(topic)
    return topic


def delete_topic(db: Session, topic: Topic) -> None:
    db.delete(topic)
    db.commit()
