import mimetypes
from pathlib import Path
from pypdf import PdfReader
import docx

ALLOWED_MIME_CATEGORIES = {
    "image/jpeg": "image",
    "image/png": "image",
    "image/webp": "image",
    "image/gif": "image",
    "application/pdf": "document",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "document",
    "text/plain": "document",
    "text/markdown": "document",
    "text/csv": "document",
    "application/json": "document",
    "audio/mpeg": "audio",
    "audio/mp3": "audio",
    "audio/wav": "audio",
    "audio/x-wav": "audio",
    "audio/mp4": "audio",
    "audio/m4a": "audio",
    "audio/ogg": "audio",
    "audio/webm": "audio",
    "video/mp4": "video",
    "video/webm": "video",
    "video/quicktime": "video",
}

EXTENSION_FALLBACK = {
    ".jpg": ("image/jpeg", "image"),
    ".jpeg": ("image/jpeg", "image"),
    ".png": ("image/png", "image"),
    ".webp": ("image/webp", "image"),
    ".pdf": ("application/pdf", "document"),
    ".docx": ("application/vnd.openxmlformats-officedocument.wordprocessingml.document", "document"),
    ".txt": ("text/plain", "document"),
    ".md": ("text/markdown", "document"),
    ".csv": ("text/csv", "document"),
    ".mp3": ("audio/mpeg", "audio"),
    ".wav": ("audio/wav", "audio"),
    ".m4a": ("audio/mp4", "audio"),
    ".ogg": ("audio/ogg", "audio"),
    ".webm": ("audio/webm", "audio"),
    ".mp4": ("video/mp4", "video"),
    ".mov": ("video/quicktime", "video"),
}


def resolve_file_type(filename: str, content_type: str | None) -> tuple[str, str]:
    ext = Path(filename).suffix.lower()
    if content_type in ALLOWED_MIME_CATEGORIES:
        return content_type, ALLOWED_MIME_CATEGORIES[content_type]
    if ext in EXTENSION_FALLBACK:
        return EXTENSION_FALLBACK[ext]
    guessed, _ = mimetypes.guess_type(filename)
    if guessed in ALLOWED_MIME_CATEGORIES:
        return guessed, ALLOWED_MIME_CATEGORIES[guessed]
    raise ValueError(f"Unsupported file type for '{filename}'.")


def extract_document_text(path: Path, mime_type: str) -> str:
    if mime_type == "application/pdf":
        reader = PdfReader(str(path))
        chunks = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(chunks).strip()[:12000]
    if mime_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = docx.Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())[:12000]
    return path.read_text(encoding="utf-8", errors="replace").strip()[:12000]
