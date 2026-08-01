from app.db.base_class import Base

from app.models.user import User  # noqa: E402,F401
from app.models.topic import TopicCategory, Topic  # noqa: E402,F401
from app.models.note import Note  # noqa: E402,F401
from app.models.flashcard import Flashcard  # noqa: E402,F401
from app.models.flashcard_progress import FlashcardProgress  # noqa: E402,F401
from app.models.quiz import Quiz, QuizQuestion, QuizAttempt  # noqa: E402,F401
from app.models.progress import Progress, Bookmark  # noqa: E402,F401
from app.models.achievement import Achievement, UserAchievement  # noqa: E402,F401
from app.models.study_plan import StudyPlan  # noqa: E402,F401
from app.models.ai_chat import AIChatHistory  # noqa: E402,F401
