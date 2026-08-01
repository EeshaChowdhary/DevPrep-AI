import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base_class import Base
from app.models.enums import FlashcardStatus

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.flashcard import Flashcard


class FlashcardProgress(Base):
    __tablename__ = "flashcard_progress"
    __table_args__ = (UniqueConstraint("user_id", "flashcard_id", name="uq_flashcard_progress_user_card"),)

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    flashcard_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("flashcards.id", ondelete="CASCADE"), index=True)

    status: Mapped[FlashcardStatus] = mapped_column(default=FlashcardStatus.UNSEEN)
    last_reviewed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user: Mapped["User"] = relationship(back_populates="flashcard_progress_records")
    flashcard: Mapped["Flashcard"] = relationship(back_populates="progress_records")
