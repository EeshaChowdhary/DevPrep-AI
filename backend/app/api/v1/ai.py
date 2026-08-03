from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.ai import AIMentorRequest, AIMentorResponse
from app.services.ai_service import ask_mentor, AIMentorError

router = APIRouter(prefix="/api/v1/ai", tags=["ai"])


@router.post("/mentor", response_model=AIMentorResponse)
def ask_mentor_route(
    payload: AIMentorRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        conversation_id, answer = ask_mentor(
            db, current_user.id, payload.prompt, payload.conversation_id
        )
    except AIMentorError as e:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e))

    return AIMentorResponse(conversation_id=conversation_id, response=answer)
