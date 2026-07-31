import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class NoteCreate(BaseModel):
    topic_id: uuid.UUID
    title: str = Field(min_length=3, max_length=200)
    summary: str | None = None
    content: str = Field(min_length=1)
    reading_time: int = Field(default=0, ge=0)


class NoteUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=200)
    summary: str | None = None
    content: str | None = Field(default=None, min_length=1)
    reading_time: int | None = Field(default=None, ge=0)


class NoteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    topic_id: uuid.UUID
    title: str
    summary: str | None
    content: str
    reading_time: int
    created_at: datetime
    updated_at: datetime
