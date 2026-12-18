from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.database import get_db
from app.models import Conversation, Message, UploadedFile, User, UserPreference
from app.rate_limit import rate_limiter
from app.schemas import ChatRequest, FeedbackRequest, MessageEditRequest
from app.services.ai_provider import ai_service

router = APIRouter(prefix="/api", tags=["chat"])

_seen_requests: dict[tuple[str, str], dict] = {}


@router.post("/chat")
async def chat(
    request: Request,
    payload: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rate_limiter.check(request)

    if payload.client_request_id:
        dedupe_key = (current_user.id, payload.client_request_id)
        if dedupe_key in _seen_requests:
            return _seen_requests[dedupe_key]

    text = (getattr(payload, "content", None) or getattr(payload, "message", None) or "").strip()


    attachment: UploadedFile | None = None
    if payload.attachment_id:
        attachment = (
            db.query(UploadedFile)
            .filter(UploadedFile.id == payload.attachment_id, UploadedFile.user_id == current_user.id)
            .first()
        )
        if not attachment:
            raise HTTPException(status_code=404, detail="Attachment not found.")

    if not text and not attachment:
        raise HTTPException(status_code=400, detail="Message or attachment is required.")

    conv: Conversation | None = None
    if payload.conversation_id:
        conv = (
            db.query(Conversation)
            .filter(Conversation.id == payload.conversation_id, Conversation.user_id == current_user.id)
            .first()
        )
    if not conv:
        title = (text or (attachment.original_name if attachment else "New Chat"))[:60]
        conv = Conversation(user_id=current_user.id, title=title)
        db.add(conv)
        db.flush()

    prefs = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    save_history = prefs.save_history if prefs else True
    ai_tone = prefs.ai_tone if prefs else "helpful"

    history_rows = (
        db.query(Message)
        .filter(Message.conversation_id == conv.id)
        .order_by(Message.created_at.asc())
        .all()
    )
    history = [{"role": m.role, "content": m.content} for m in history_rows]

    user_msg = Message(
        conversation_id=conv.id,
        role="user",
        content=text or f"[Attached: {attachment.original_name}]",
        # Before (causes TypeError)
msg = Message(
    conversation_id=conversation.id,
    role="user",
    content=payload.content,
    attachment_id=payload.attachment_id,
)
    user_msg = Message(
    conversation_id=conv.id,
    role="user",
    content=text or f"[Attached: {attachment.original_name}]",
    status="sent",
)
    if save_history:
        db.add(user_msg)
        db.flush()

    att_path = Path(attachment.stored_path) if attachment else None
    att_mime = attachment.mime_type if attachment else None
    att_context = attachment.extracted_summary if attachment else None

    try:
        reply_text = await ai_service.generate_chat_reply(
            history=history,
            user_message=text or f"Please analyze the attached file '{attachment.original_name}'.",
            attachment_path=att_path,
            attachment_mime=att_mime,
            attachment_context=att_context,
            ai_tone=ai_tone,
        )
    except Exception as exc:
        db.rollback()
        raise HTTPException(status_code=502, detail=f"AI provider error: {exc}")

    assistant_msg = Message(
        conversation_id=conv.id,
        role="assistant",
        content=reply_text,
        status="delivered",
    )
    if save_history:
        db.add(assistant_msg)
        db.commit()
        db.refresh(user_msg)
        db.refresh(assistant_msg)

    result = {
        "reply": reply_text,
        "conversation_id": conv.id,
        "conversation_title": conv.title,
        "user_message_id": user_msg.id if save_history else None,
        "message_id": assistant_msg.id if save_history else None,
    }

    if payload.client_request_id:
        _seen_requests[(current_user.id, payload.client_request_id)] = result

    return result


@router.post("/messages/{message_id}/regenerate")
async def regenerate_message(
    message_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    target = (
        db.query(Message)
        .join(Conversation, Conversation.id == Message.conversation_id)
        .filter(Message.id == message_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not target:
        raise HTTPException(status_code=404, detail="Message not found.")

    prior_msgs = (
        db.query(Message)
        .filter(Message.conversation_id == target.conversation_id, Message.created_at < target.created_at)
        .order_by(Message.created_at.asc())
        .all()
    )
    history = [{"role": m.role, "content": m.content} for m in prior_msgs]
    last_user = next((m.content for m in reversed(prior_msgs) if m.role == "user"), "Continue.")

    new_reply = await ai_service.generate_chat_reply(history=history, user_message=last_user)
    target.content = new_reply
    target.status = "regenerated"
    db.commit()
    db.refresh(target)
    return {"id": target.id, "reply": target.content, "status": target.status}


@router.patch("/messages/{message_id}")
def edit_message(
    message_id: str,
    payload: MessageEditRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    msg = (
        db.query(Message)
        .join(Conversation, Conversation.id == Message.conversation_id)
        .filter(Message.id == message_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    msg.content = payload.content.strip()
    msg.status = "edited"
    db.commit()
    return {"id": msg.id, "content": msg.content, "status": msg.status}


@router.delete("/messages/{message_id}")
def delete_message(
    message_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    msg = (
        db.query(Message)
        .join(Conversation, Conversation.id == Message.conversation_id)
        .filter(Message.id == message_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    db.delete(msg)
    db.commit()
    return {"status": "deleted", "id": message_id}


@router.post("/messages/{message_id}/feedback")
def message_feedback(
    message_id: str,
    payload: FeedbackRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    msg = (
        db.query(Message)
        .join(Conversation, Conversation.id == Message.conversation_id)
        .filter(Message.id == message_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    msg.feedback = payload.feedback
    db.commit()
    return {"id": msg.id, "feedback": msg.feedback}
