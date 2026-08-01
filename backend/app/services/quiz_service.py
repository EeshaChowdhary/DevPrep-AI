import uuid
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.quiz import Quiz, QuizQuestion
from app.repositories.quiz_repo import (
    get_quiz_by_id,
    list_quizzes_by_topic,
    create_quiz,
    update_quiz,
    delete_quiz,
    list_questions_by_quiz,
    bulk_create_questions,
    create_attempt,
    list_attempts_by_user_and_quiz,
)
from app.repositories.topic_repo import get_topic_by_id


class QuizError(Exception):
    pass


class QuizNotFoundError(QuizError):
    pass


def create_new_quiz(db: Session, topic_id: uuid.UUID, title: str, difficulty) -> Quiz:
    if get_topic_by_id(db, topic_id) is None:
        raise QuizError("Topic does not exist")
    return create_quiz(db, topic_id=topic_id, title=title, difficulty=difficulty)


def get_quiz_or_404(db: Session, quiz_id: uuid.UUID) -> Quiz:
    quiz = get_quiz_by_id(db, quiz_id)
    if quiz is None:
        raise QuizNotFoundError("Quiz not found")
    return quiz


def list_quizzes_for_topic(db: Session, topic_id: uuid.UUID) -> list[Quiz]:
    if get_topic_by_id(db, topic_id) is None:
        raise QuizError("Topic does not exist")
    return list_quizzes_by_topic(db, topic_id)


def update_existing_quiz(db: Session, quiz_id: uuid.UUID, **kwargs) -> Quiz:
    quiz = get_quiz_or_404(db, quiz_id)
    return update_quiz(db, quiz, **kwargs)


def delete_existing_quiz(db: Session, quiz_id: uuid.UUID) -> None:
    quiz = get_quiz_or_404(db, quiz_id)
    delete_quiz(db, quiz)


def add_questions_bulk(db: Session, quiz_id: uuid.UUID, questions: list[dict]) -> list[QuizQuestion]:
    get_quiz_or_404(db, quiz_id)
    return bulk_create_questions(db, quiz_id, questions)


def list_questions_safe(db: Session, quiz_id: uuid.UUID) -> list[dict]:
    quiz = get_quiz_or_404(db, quiz_id)
    questions = list_questions_by_quiz(db, quiz_id)
    return [
        {
            "id": q.id,
            "question_text": q.question_text,
            "options": q.options,
            "difficulty": quiz.difficulty,
            "points": q.points,
        }
        for q in questions
    ]


def submit_quiz(
    db: Session, user_id: uuid.UUID, quiz_id: uuid.UUID, submitted_answers: dict[uuid.UUID, str]
) -> dict:
    get_quiz_or_404(db, quiz_id)
    questions = list_questions_by_quiz(db, quiz_id)

    if not questions:
        raise QuizError("Quiz has no questions")

    total_questions = len(questions)
    score = 0
    correct_count = 0
    results = []

    for q in questions:
        your_answer = submitted_answers.get(q.id)
        is_correct = your_answer is not None and your_answer == q.correct_answer
        if is_correct:
            score += q.points
            correct_count += 1

        results.append(
            {
                "question_id": q.id,
                "question_text": q.question_text,
                "your_answer": your_answer,
                "correct_answer": q.correct_answer,
                "is_correct": is_correct,
                "explanation": q.explanation,
                "points": q.points,
            }
        )

    percentage = round((correct_count / total_questions) * 100, 2)
    now = datetime.now(timezone.utc)

    stored_answers = {str(k): v for k, v in submitted_answers.items()}

    attempt = create_attempt(
        db,
        user_id=user_id,
        quiz_id=quiz_id,
        score=score,
        percentage=percentage,
        answers=stored_answers,
        completed_at=now,
    )

    return {
        "attempt_id": attempt.id,
        "score": score,
        "total_questions": total_questions,
        "percentage": percentage,
        "results": results,
    }


def list_attempts_for_user(db: Session, user_id: uuid.UUID, quiz_id: uuid.UUID):
    get_quiz_or_404(db, quiz_id)
    return list_attempts_by_user_and_quiz(db, user_id, quiz_id)
