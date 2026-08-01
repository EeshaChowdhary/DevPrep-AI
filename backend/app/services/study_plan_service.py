import uuid

from sqlalchemy.orm import Session

from app.models.study_plan import StudyPlan
from app.repositories.study_plan_repo import (
    get_study_plan_by_id,
    list_study_plans_for_user,
    create_study_plan,
    delete_study_plan,
)


class StudyPlanError(Exception):
    pass


class StudyPlanNotFoundError(StudyPlanError):
    pass


class StudyPlanForbiddenError(StudyPlanError):
    pass


def create_new_study_plan(db: Session, user_id: uuid.UUID, **kwargs) -> StudyPlan:
    return create_study_plan(db, user_id=user_id, **kwargs)


def list_plans_for_user(db: Session, user_id: uuid.UUID) -> list[StudyPlan]:
    return list_study_plans_for_user(db, user_id)


def get_plan_or_404(db: Session, user_id: uuid.UUID, plan_id: uuid.UUID) -> StudyPlan:
    plan = get_study_plan_by_id(db, plan_id)
    if plan is None:
        raise StudyPlanNotFoundError("Study plan not found")
    if plan.user_id != user_id:
        raise StudyPlanForbiddenError("This study plan does not belong to you")
    return plan


def delete_existing_plan(db: Session, user_id: uuid.UUID, plan_id: uuid.UUID) -> None:
    plan = get_plan_or_404(db, user_id, plan_id)
    delete_study_plan(db, plan)
