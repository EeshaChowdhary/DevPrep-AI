import enum


class TopicDifficulty(str, enum.Enum):
    BEGINNER = "BEGINNER"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"


class CardDifficulty(str, enum.Enum):
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"


class ProgressStatus(str, enum.Enum):
    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"


class PlanType(str, enum.Enum):
    THIRTY_MIN = "THIRTY_MIN"
    ONE_HOUR = "ONE_HOUR"
    WEEKEND = "WEEKEND"
    INTERVIEW_TOMORROW = "INTERVIEW_TOMORROW"


class ChatRole(str, enum.Enum):
    USER = "USER"
    ASSISTANT = "ASSISTANT"


class FlashcardStatus(str, enum.Enum):
    UNSEEN = "UNSEEN"
    KNOWN = "KNOWN"
    REVIEW_AGAIN = "REVIEW_AGAIN"
