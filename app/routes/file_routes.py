import uuid
from fastapi import APIRouter, Depends, File, HTTPException, Request, UploadFile
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.config import get_settings
from app.database import get_db
from app.models import UploadedFile, User
from app.rate_limit import rate_limiter
from app.services.ai_provider import ai_service
from app.services.file_processor import extract_document_text, resolve_file_type

router = APIRouter(prefix="/api/files", tags=["files"])
settings = get_settings()


@router.post("/upload")
async def upload_file(
    request: Request,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rate_limiter.check(request)
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename.")

    try:
        mime_type, category = resolve_file_type(file.filename, file.content_type)
    except ValueError as exc:
        raise HTTPException(status_code=415, detail=str(exc))

    data = await file.read()
    size_bytes = len(data)
    if size_bytes == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if size_bytes > settings.MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File exceeds max allowed size of {settings.MAX_UPLOAD_BYTES // (1024 * 1024)} MB.",
        )

    safe_name = f"{uuid.uuid4()}_{file.filename.replace('/', '_').replace('..', '')}"
    stored_path = settings.upload_path / safe_name
    stored_path.write_bytes(data)

    extracted_summary: str | None = None
    if category == "document":
        extracted_summary = extract_document_text(stored_path, mime_type)
    elif category == "audio":
        try:
            transcript = await ai_service.transcribe_audio(stored_path, file.filename)
            extracted_summary = f"Audio transcript: {transcript}"
        except Exception as exc:
            extracted_summary = f"Audio saved ({file.filename}); transcription unavailable: {exc}"
    elif category == "video":
        extracted_summary = f"Video file '{file.filename}' uploaded ({size_bytes} bytes)."
    elif category == "image":
        extracted_summary = f"Image file '{file.filename}' uploaded ({size_bytes} bytes)."

    record = UploadedFile(
        user_id=current_user.id,
        original_name=file.filename,
        stored_path=str(stored_path),
        mime_type=mime_type,
        file_category=category,
        size_bytes=size_bytes,
        extracted_summary=extracted_summary,
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "id": record.id,
        "filename": record.original_name,
        "mime_type": record.mime_type,
        "category": record.file_category,
        "size_bytes": record.size_bytes,
        "summary": record.extracted_summary,
    }
