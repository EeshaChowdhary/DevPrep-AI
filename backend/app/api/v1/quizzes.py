import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.quiz import (
    QuizCreate,
    QuizUpdate,
    QuizResponse,
    QuizQuestionBulkCreate,
    QuizQuestionSafeResponse,
    QuizSubmitRequest,
    QuizSubmitResponse,
    QuizAttemptResponse,
)
from app.services.quiz_service import (
    create_new_quiz,
    get_quiz_or_404,
    list_quizzes_for_topic,
    update_existing_quiz,
    delete_existing_quiz,
    add_questions_bulk,
    list_questions_safe,
    submit_quiz,
    list_attempts_for_user,
    QuizError,
    QuizNotFoundError,
)

router = APIRouter(prefix="/api/v1/quizzes", tags=["quizzes"])


@router.post("", response_model=QuizResponse, status_code=status.HTTP_201_CREATED)
def create_quiz_route(
    payload: QuizCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return create_new_quiz(db, payload.topic_id, payload.title, payload.difficulty)
    except QuizError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=list[QuizResponse])
def list_quizzes_route(topic_id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        return list_quizzes_for_topic(db, topic_id)
    except QuizError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{quiz_id}", response_model=QuizResponse)
def get_quiz_route(quiz_id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        return get_quiz_or_404(db, quiz_id)
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{quiz_id}", response_model=QuizResponse)
def update_quiz_route(
    quiz_id: uuid.UUID,
    payload: QuizUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return update_existing_quiz(db, quiz_id, **payload.model_dump())
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.delete("/{quiz_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_quiz_route(
    quiz_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        delete_existing_quiz(db, quiz_id)
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{quiz_id}/questions/bulk", response_model=list[QuizQuestionSafeResponse], status_code=status.HTTP_201_CREATED)
def bulk_add_questions_route(
    quiz_id: uuid.UUID,
    payload: QuizQuestionBulkCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        quiz = get_quiz_or_404(db, quiz_id)
        created = add_questions_bulk(db, quiz_id, [q.model_dump() for q in payload.questions])
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

    return [
        QuizQuestionSafeResponse(
            id=q.id, question_text=q.question_text, options=q.options,
            difficulty=quiz.difficulty, points=q.points,
        )
        for q in created
    ]


@router.get("/{quiz_id}/questions", response_model=list[QuizQuestionSafeResponse])
def list_questions_route(quiz_id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        return list_questions_safe(db, quiz_id)
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{quiz_id}/submit", response_model=QuizSubmitResponse)
def submit_quiz_route(
    quiz_id: uuid.UUID,
    payload: QuizSubmitRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return submit_quiz(db, current_user.id, quiz_id, payload.answers)
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except QuizError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{quiz_id}/attempts", response_model=list[QuizAttemptResponse])
def list_attempts_route(
    quiz_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return list_attempts_for_user(db, current_user.id, quiz_id)
    except QuizNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
