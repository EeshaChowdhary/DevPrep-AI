import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.study_plan import StudyPlan


def get_study_plan_by_id(db: Session, plan_id: uuid.UUID) -> StudyPlan | None:
    return db.get(StudyPlan, plan_id)


def list_study_plans_for_user(db: Session, user_id: uuid.UUID) -> list[StudyPlan]:
    query = select(StudyPlan).where(StudyPlan.user_id == user_id).order_by(StudyPlan.created_at.desc())
    return list(db.execute(query).scalars().all())


def create_study_plan(db: Session, **kwargs) -> StudyPlan:
    plan = StudyPlan(**kwargs)
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


def delete_study_plan(db: Session, plan: StudyPlan) -> None:
    db.delete(plan)
    db.commit()
