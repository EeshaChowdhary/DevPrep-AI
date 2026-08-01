import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Text, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base
from app.models.enums import CardDifficulty

if TYPE_CHECKING:
    from app.models.topic import Topic
    from app.models.flashcard_progress import FlashcardProgress


class Flashcard(Base):
    __tablename__ = "flashcards"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    topic_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"), index=True)

    question: Mapped[str] = mapped_column(Text)
    answer: Mapped[str] = mapped_column(Text)
    difficulty: Mapped[CardDifficulty] = mapped_column(default=CardDifficulty.EASY)
    hint: Mapped[str | None] = mapped_column(Text, nullable=True)
    display_order: Mapped[int] = mapped_column(Integer, default=0)

    topic: Mapped["Topic"] = relationship(back_populates="flashcards")
    progress_records: Mapped[list["FlashcardProgress"]] = relationship(
        back_populates="flashcard", cascade="all, delete-orphan"
    )
