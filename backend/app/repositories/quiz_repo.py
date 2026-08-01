import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.quiz import Quiz, QuizQuestion, QuizAttempt


def get_quiz_by_id(db: Session, quiz_id: uuid.UUID) -> Quiz | None:
    return db.get(Quiz, quiz_id)


def list_quizzes_by_topic(db: Session, topic_id: uuid.UUID) -> list[Quiz]:
    query = select(Quiz).where(Quiz.topic_id == topic_id)
    return list(db.execute(query).scalars().all())


def create_quiz(db: Session, **kwargs) -> Quiz:
    quiz = Quiz(**kwargs)
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    return quiz


def update_quiz(db: Session, quiz: Quiz, **kwargs) -> Quiz:
    for key, value in kwargs.items():
        if value is not None:
            setattr(quiz, key, value)
    db.commit()
    db.refresh(quiz)
    return quiz


def delete_quiz(db: Session, quiz: Quiz) -> None:
    db.delete(quiz)
    db.commit()


def list_questions_by_quiz(db: Session, quiz_id: uuid.UUID) -> list[QuizQuestion]:
    query = select(QuizQuestion).where(QuizQuestion.quiz_id == quiz_id)
    return list(db.execute(query).scalars().all())


def bulk_create_questions(db: Session, quiz_id: uuid.UUID, questions: list[dict]) -> list[QuizQuestion]:
    records = [QuizQuestion(quiz_id=quiz_id, **q) for q in questions]
    db.add_all(records)
    db.commit()
    for r in records:
        db.refresh(r)
    return records


def create_attempt(db: Session, **kwargs) -> QuizAttempt:
    attempt = QuizAttempt(**kwargs)
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    return attempt


def list_attempts_by_user_and_quiz(db: Session, user_id: uuid.UUID, quiz_id: uuid.UUID) -> list[QuizAttempt]:
    query = (
        select(QuizAttempt)
        .where(QuizAttempt.user_id == user_id, QuizAttempt.quiz_id == quiz_id)
        .order_by(QuizAttempt.started_at.desc())
    )
    return list(db.execute(query).scalars().all())
