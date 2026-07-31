import uuid
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import TopicDifficulty


class TopicCreate(BaseModel):
    category_id: uuid.UUID
    prerequisite_topic_id: uuid.UUID | None = None
    title: str = Field(min_length=3, max_length=200)
    difficulty: TopicDifficulty
    estimated_minutes: int = Field(default=0, ge=0)
    icon: str | None = None
    color: str | None = None
    display_order: int = 0
    is_published: bool = False


class TopicUpdate(BaseModel):
    category_id: uuid.UUID | None = None
    prerequisite_topic_id: uuid.UUID | None = None
    title: str | None = Field(default=None, min_length=3, max_length=200)
    difficulty: TopicDifficulty | None = None
    estimated_minutes: int | None = Field(default=None, ge=0)
    icon: str | None = None
    color: str | None = None
    display_order: int | None = None
    is_published: bool | None = None


class TopicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    category_id: uuid.UUID
    prerequisite_topic_id: uuid.UUID | None
    title: str
    slug: str
    difficulty: TopicDifficulty
    estimated_minutes: int
    icon: str | None
    color: str | None
    display_order: int
    is_published: bool
