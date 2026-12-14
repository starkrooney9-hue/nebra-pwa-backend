import base64
import tempfile
from pathlib import Path
from fastapi import APIRouter, Depends, File, HTTPException, Request, UploadFile
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.database import get_db
from app.models import Conversation, Message, User, UserPreference
from app.rate_limit import rate_limiter
from app.schemas import VoiceTurnRequest
from app.services.ai_provider import ai_service

router = APIRouter(prefix="/api/voice", tags=["voice"])


@router.post("/transcribe")
async def transcribe(
    request: Request,
    audio: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
):
    rate_limiter.check(request)
    suffix = Path(audio.filename or "audio.webm").suffix or ".webm"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await audio.read())
        tmp_path = Path(tmp.name)
    try:
        text = await ai_service.transcribe_audio(tmp_path, audio.filename or "voice.webm")
        return {"transcript": text}
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc))
    finally:
        tmp_path.unlink(missing_ok=True)


@router.post("/turn")
async def voice_turn(
    request: Request,
    payload: VoiceTurnRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rate_limiter.check(request)
    conv = None
    if payload.conversation_id:
        conv = (
            db.query(Conversation)
            .filter(Conversation.id == payload.conversation_id, Conversation.user_id == current_user.id)
            .first()
        )
    if not conv:
        conv = Conversation(user_id=current_user.id, title=payload.transcript[:50] or "Voice Chat")
        db.add(conv)
        db.flush()

    history = [{"role": m.role, "content": m.content} for m in conv.messages]
    db.add(Message(conversation_id=conv.id, role="user", content=payload.transcript, status="sent"))

    reply = await ai_service.generate_chat_reply(history=history, user_message=payload.transcript)
    db.add(Message(conversation_id=conv.id, role="assistant", content=reply, status="delivered"))
    db.commit()

    prefs = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    audio_b64 = None
    if payload.speak_reply:
        try:
            mp3_bytes = await ai_service.synthesize_speech(reply, voice=prefs.voice_name if prefs else None)
            audio_b64 = base64.b64encode(mp3_bytes).decode("utf-8")
        except Exception:
            audio_b64 = None

    return {
        "conversation_id": conv.id,
        "transcript": payload.transcript,
        "reply": reply,
        "audio_mp3_base64": audio_b64,
    }
