import uuid
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import CardDifficulty, FlashcardStatus


class FlashcardCreate(BaseModel):
    topic_id: uuid.UUID
    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)
    difficulty: CardDifficulty = CardDifficulty.EASY
    hint: str | None = None
    display_order: int = 0


class FlashcardUpdate(BaseModel):
    question: str | None = Field(default=None, min_length=1)
    answer: str | None = Field(default=None, min_length=1)
    difficulty: CardDifficulty | None = None
    hint: str | None = None
    display_order: int | None = None


class FlashcardResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    topic_id: uuid.UUID
    question: str
    answer: str
    difficulty: CardDifficulty
    hint: str | None
    display_order: int


class FlashcardWithProgress(FlashcardResponse):
    status: FlashcardStatus = FlashcardStatus.UNSEEN


class MarkFlashcardStatus(BaseModel):
    status: FlashcardStatus
