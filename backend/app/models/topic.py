import uuid
from typing import TYPE_CHECKING

from sqlalchemy import String, Integer, Boolean, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base
from app.models.enums import TopicDifficulty

if TYPE_CHECKING:
    from app.models.note import Note
    from app.models.flashcard import Flashcard
    from app.models.quiz import Quiz
    from app.models.progress import Progress


class TopicCategory(Base):
    __tablename__ = "topic_categories"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(100))
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)

    topics: Mapped[list["Topic"]] = relationship(back_populates="category")


class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    category_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("topic_categories.id"), index=True)
    prerequisite_topic_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("topics.id"), nullable=True, index=True
    )

    title: Mapped[str] = mapped_column(String(200))
    slug: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    difficulty: Mapped[TopicDifficulty] = mapped_column(SQLEnum(TopicDifficulty))
    estimated_minutes: Mapped[int] = mapped_column(Integer, default=0)
    icon: Mapped[str | None] = mapped_column(String(100), nullable=True)
    color: Mapped[str | None] = mapped_column(String(20), nullable=True)
    display_order: Mapped[int] = mapped_column(Integer, default=0)
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)

    category: Mapped["TopicCategory"] = relationship(back_populates="topics")
    prerequisite: Mapped["Topic | None"] = relationship(remote_side=[id])

    notes: Mapped[list["Note"]] = relationship(back_populates="topic", cascade="all, delete-orphan")
    flashcards: Mapped[list["Flashcard"]] = relationship(back_populates="topic", cascade="all, delete-orphan")
    quizzes: Mapped[list["Quiz"]] = relationship(back_populates="topic", cascade="all, delete-orphan")
    progress_records: Mapped[list["Progress"]] = relationship(back_populates="topic")
