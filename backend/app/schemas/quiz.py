import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import CardDifficulty


class QuizCreate(BaseModel):
    topic_id: uuid.UUID
    title: str = Field(min_length=3, max_length=200)
    difficulty: CardDifficulty = CardDifficulty.EASY


class QuizUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=200)
    difficulty: CardDifficulty | None = None


class QuizResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    topic_id: uuid.UUID
    title: str
    difficulty: CardDifficulty


class QuizQuestionCreate(BaseModel):
    question_text: str = Field(min_length=1)
    options: dict[str, str]
    correct_answer: str
    explanation: str | None = None
    points: int = Field(default=10, ge=1)


class QuizQuestionBulkCreate(BaseModel):
    questions: list[QuizQuestionCreate] = Field(min_length=1)


class QuizQuestionSafeResponse(BaseModel):
    id: uuid.UUID
    question_text: str
    options: dict[str, str]
    difficulty: CardDifficulty
    points: int


class QuizSubmitRequest(BaseModel):
    answers: dict[uuid.UUID, str]


class QuestionResult(BaseModel):
    question_id: uuid.UUID
    question_text: str
    your_answer: str | None
    correct_answer: str
    is_correct: bool
    explanation: str | None
    points: int


class QuizSubmitResponse(BaseModel):
    attempt_id: uuid.UUID
    score: int
    total_questions: int
    percentage: float
    results: list[QuestionResult]


class QuizAttemptResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    quiz_id: uuid.UUID
    score: int
    percentage: float
    started_at: datetime
    completed_at: datetime | None
    time_taken: int | None
