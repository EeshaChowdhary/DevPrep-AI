import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.study_plan import StudyPlanCreate, StudyPlanResponse
from app.services.study_plan_service import (
    create_new_study_plan,
    list_plans_for_user,
    get_plan_or_404,
    delete_existing_plan,
    StudyPlanNotFoundError,
    StudyPlanForbiddenError,
)

router = APIRouter(prefix="/api/v1/study-plans", tags=["study-plans"])


@router.post("", response_model=StudyPlanResponse, status_code=status.HTTP_201_CREATED)
def create_study_plan_route(
    payload: StudyPlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_new_study_plan(db, current_user.id, **payload.model_dump())


@router.get("", response_model=list[StudyPlanResponse])
def list_study_plans_route(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return list_plans_for_user(db, current_user.id)


@router.get("/{plan_id}", response_model=StudyPlanResponse)
def get_study_plan_route(
    plan_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return get_plan_or_404(db, current_user.id, plan_id)
    except StudyPlanNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except StudyPlanForbiddenError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))


@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_study_plan_route(
    plan_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        delete_existing_plan(db, current_user.id, plan_id)
    except StudyPlanNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except StudyPlanForbiddenError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
