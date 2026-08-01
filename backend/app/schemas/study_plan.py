import uuid
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import PlanType


class StudyPlanCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    plan_type: PlanType
    generated_for: date
    content: dict = Field(min_length=1)


class StudyPlanResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    title: str
    plan_type: PlanType
    generated_for: date
    content: dict
    created_at: datetime
