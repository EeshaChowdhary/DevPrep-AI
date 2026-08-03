import uuid

from groq import Groq
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.enums import ChatRole
from app.repositories.ai_chat_repo import save_message, get_conversation_history


class AIMentorError(Exception):
    pass


SYSTEM_PROMPT = (
    "You are the AI Mentor inside DevPrep AI, a developer interview-prep platform. "
    "Give clear, concise, beginner-friendly explanations with short code examples "
    "when relevant. Keep responses under 200 words unless the user explicitly asks "
    "for more detail."
)


def _get_client() -> Groq:
    if not settings.GROQ_API_KEY:
        raise AIMentorError("AI Mentor is not configured. Missing GROQ_API_KEY.")
    return Groq(api_key=settings.GROQ_API_KEY)


def ask_mentor(
    db: Session, user_id: uuid.UUID, prompt: str, conversation_id: uuid.UUID | None
) -> tuple[uuid.UUID, str]:
    convo_id = conversation_id or uuid.uuid4()

    history = get_conversation_history(db, user_id, convo_id) if conversation_id else []
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h in history:
        messages.append({
            "role": "user" if h.role == ChatRole.USER else "assistant",
            "content": h.message,
        })
    messages.append({"role": "user", "content": prompt})

    client = _get_client()
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=500,
        )
    except Exception as e:
        raise AIMentorError("AI Mentor request failed: " + str(e))

    answer = response.choices[0].message.content

    save_message(db, user_id, convo_id, ChatRole.USER, prompt)
    save_message(db, user_id, convo_id, ChatRole.ASSISTANT, answer)

    return convo_id, answer
