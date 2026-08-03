import uuid
from pydantic import BaseModel, Field


class AIMentorRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    conversation_id: uuid.UUID | None = None


class AIMentorResponse(BaseModel):
    conversation_id: uuid.UUID
    response: str
