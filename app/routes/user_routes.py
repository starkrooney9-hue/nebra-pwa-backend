from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.database import get_db
from app.models import Conversation, User, UserPreference
from app.schemas import PreferencesUpdateRequest

router = APIRouter(prefix="/api", tags=["user"])


@router.get("/preferences")
def get_preferences(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    prefs = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    if not prefs:
        prefs = UserPreference(user_id=current_user.id)
        db.add(prefs)
        db.commit()
        db.refresh(prefs)
    return {
        "theme": prefs.theme,
        "language": prefs.language,
        "voice_name": prefs.voice_name,
        "speech_speed": prefs.speech_speed,
        "ai_tone": prefs.ai_tone,
        "notifications_enabled": prefs.notifications_enabled,
        "save_history": prefs.save_history,
    }


@router.put("/preferences")
def update_preferences(
    payload: PreferencesUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    prefs = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    if not prefs:
        prefs = UserPreference(user_id=current_user.id)
        db.add(prefs)
        db.flush()

    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(prefs, field, value)

    db.commit()
    db.refresh(prefs)
    return {
        "theme": prefs.theme,
        "language": prefs.language,
        "voice_name": prefs.voice_name,
        "speech_speed": prefs.speech_speed,
        "ai_tone": prefs.ai_tone,
        "notifications_enabled": prefs.notifications_enabled,
        "save_history": prefs.save_history,
    }


@router.post("/reports")
def report_problem(body: dict, current_user: User = Depends(get_current_user)):
    return {"status": "received", "user_id": current_user.id, "details": body}


@router.delete("/history")
def delete_all_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.query(Conversation).filter(Conversation.user_id == current_user.id).delete()
    db.commit()
    return {"status": "all_history_deleted"}
