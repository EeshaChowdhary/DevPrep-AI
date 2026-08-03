from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db import base  # noqa: F401
from app.api.v1.auth import router as auth_router
from app.api.v1.topics import router as topics_router
from app.api.v1.notes import router as notes_router
from app.api.v1.flashcards import router as flashcards_router
from app.api.v1.quizzes import router as quizzes_router
from app.api.v1.study_plans import router as study_plans_router
from app.api.v1.ai import router as ai_router

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(topics_router)
app.include_router(notes_router)
app.include_router(flashcards_router)
app.include_router(quizzes_router)
app.include_router(study_plans_router)
app.include_router(ai_router)


@app.get("/health")
def health_check():
    return {"status": "ok", "environment": settings.ENVIRONMENT}
