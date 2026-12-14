from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.database import get_db
from app.models import Conversation, Message, User
from app.schemas import ConversationRenameRequest, ConversationSaveRequest

router = APIRouter(prefix="/api/conversations", tags=["conversations"])


@router.get("")
def list_conversations(
    q: str | None = Query(default=None),
    saved_only: bool = Query(default=False),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Conversation).filter(Conversation.user_id == current_user.id)
    if saved_only:
        query = query.filter(Conversation.is_saved.is_(True))
    if q and q.strip():
        pattern = f"%{q.strip()}%"
        query = query.filter(Conversation.title.ilike(pattern))
    convs = query.order_by(Conversation.updated_at.desc()).all()
    return [
        {
            "id": c.id,
            "title": c.title,
            "is_saved": c.is_saved,
            "created_at": c.created_at.isoformat(),
            "updated_at": c.updated_at.isoformat(),
        }
        for c in convs
    ]


@router.post("")
def create_conversation(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    conv = Conversation(user_id=current_user.id, title="New Chat")
    db.add(conv)
    db.commit()
    db.refresh(conv)
    return {"id": conv.id, "title": conv.title, "is_saved": conv.is_saved}


@router.get("/{conversation_id}")
def get_conversation(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conv = (
        db.query(Conversation)
        .filter(Conversation.id == conversation_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    return {
        "id": conv.id,
        "title": conv.title,
        "is_saved": conv.is_saved,
        "messages": [
            {
                "id": m.id,
                "role": m.role,
                "content": m.content,
                "attachment_id": m.attachment_id,
                "feedback": m.feedback,
                "status": m.status,
                "created_at": m.created_at.isoformat(),
            }
            for m in conv.messages
        ],
    }


@router.patch("/{conversation_id}")
def rename_conversation(
    conversation_id: str,
    payload: ConversationRenameRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conv = (
        db.query(Conversation)
        .filter(Conversation.id == conversation_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    conv.title = payload.title.strip()
    db.commit()
    return {"id": conv.id, "title": conv.title}


@router.patch("/{conversation_id}/save")
def save_conversation(
    conversation_id: str,
    payload: ConversationSaveRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conv = (
        db.query(Conversation)
        .filter(Conversation.id == conversation_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    conv.is_saved = payload.is_saved
    db.commit()
    return {"id": conv.id, "is_saved": conv.is_saved}


@router.post("/{conversation_id}/clear")
def clear_conversation(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conv = (
        db.query(Conversation)
        .filter(Conversation.id == conversation_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    db.query(Message).filter(Message.conversation_id == conv.id).delete()
    db.commit()
    return {"status": "cleared", "id": conv.id}


@router.delete("/{conversation_id}")
def delete_conversation(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conv = (
        db.query(Conversation)
        .filter(Conversation.id == conversation_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    db.delete(conv)
    db.commit()
    return {"status": "deleted", "id": conversation_id}


@router.get("/{conversation_id}/export")
def export_conversation(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conv = (
        db.query(Conversation)
        .filter(Conversation.id == conversation_id, Conversation.user_id == current_user.id)
        .first()
    )
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    lines = [f"# {conv.title}\n"]
    for m in conv.messages:
        who = "You" if m.role == "user" else "NEBRA"
        lines.append(f"**{who}** ({m.created_at.isoformat()}):\n{m.content}\n")
    return {"title": conv.title, "markdown": "\n".join(lines)}
