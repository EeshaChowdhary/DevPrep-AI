import uuid

from sqlalchemy.orm import Session

from app.models.topic import Topic
from app.models.enums import TopicDifficulty
from app.repositories.topic_repo import (
    get_category_by_id,
    get_topic_by_id,
    get_topic_by_slug,
    list_topics,
    create_topic,
    update_topic,
    delete_topic,
)
from app.utils.text import slugify


class TopicError(Exception):
    pass


class TopicNotFoundError(TopicError):
    pass


def _unique_slug(db: Session, title: str) -> str:
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    while get_topic_by_slug(db, slug) is not None:
        counter += 1
        slug = f"{base_slug}-{counter}"
    return slug


def create_new_topic(
    db: Session,
    category_id: uuid.UUID,
    title: str,
    difficulty: TopicDifficulty,
    prerequisite_topic_id: uuid.UUID | None = None,
    estimated_minutes: int = 0,
    icon: str | None = None,
    color: str | None = None,
    display_order: int = 0,
    is_published: bool = False,
) -> Topic:
    if get_category_by_id(db, category_id) is None:
        raise TopicError("Category does not exist")

    if prerequisite_topic_id is not None and get_topic_by_id(db, prerequisite_topic_id) is None:
        raise TopicError("Prerequisite topic does not exist")

    slug = _unique_slug(db, title)

    return create_topic(
        db,
        category_id=category_id,
        prerequisite_topic_id=prerequisite_topic_id,
        title=title,
        slug=slug,
        difficulty=difficulty,
        estimated_minutes=estimated_minutes,
        icon=icon,
        color=color,
        display_order=display_order,
        is_published=is_published,
    )


def get_topic_or_404(db: Session, topic_id: uuid.UUID) -> Topic:
    topic = get_topic_by_id(db, topic_id)
    if topic is None:
        raise TopicNotFoundError("Topic not found")
    return topic


def list_all_topics(
    db: Session,
    skip: int,
    limit: int,
    category_id: uuid.UUID | None,
    difficulty: TopicDifficulty | None,
    search: str | None,
):
    return list_topics(db, skip, limit, category_id, difficulty, search)


def update_existing_topic(db: Session, topic_id: uuid.UUID, **kwargs) -> Topic:
    topic = get_topic_or_404(db, topic_id)

    if kwargs.get("category_id") is not None and get_category_by_id(db, kwargs["category_id"]) is None:
        raise TopicError("Category does not exist")

    if kwargs.get("title") is not None:
        kwargs["slug"] = _unique_slug(db, kwargs["title"])

    return update_topic(db, topic, **kwargs)


def delete_existing_topic(db: Session, topic_id: uuid.UUID) -> None:
    topic = get_topic_or_404(db, topic_id)
    delete_topic(db, topic)
