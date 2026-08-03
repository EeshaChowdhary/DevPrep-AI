import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ai_chat import AIChatHistory
from app.models.enums import ChatRole


def save_message(
    db: Session, user_id: uuid.UUID, conversation_id: uuid.UUID, role: ChatRole, message: str
) -> AIChatHistory:
    record = AIChatHistory(
        user_id=user_id, conversation_id=conversation_id, role=role, message=message
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_conversation_history(
    db: Session, user_id: uuid.UUID, conversation_id: uuid.UUID
) -> list[AIChatHistory]:
    query = (
        select(AIChatHistory)
        .where(AIChatHistory.user_id == user_id, AIChatHistory.conversation_id == conversation_id)
        .order_by(AIChatHistory.created_at)
    )
    return list(db.execute(query).scalars().all())
