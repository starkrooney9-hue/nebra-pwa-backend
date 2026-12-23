import os
from pathlib import Path
from fastapi import APIRouter, HTTPException
import psycopg
from psycopg.rows import dict_row

router = APIRouter()
SEED_FILE = Path(__file__).resolve().parent.parent / "db" / "seed_legal.sql"


def seed_legal_documents() -> None:
    db_url = os.environ.get("DATABASE_URL")
    if not db_url or not SEED_FILE.exists():
        return
    sql = SEED_FILE.read_text(encoding="utf-8")
    try:
        with psycopg.connect(db_url) as conn:
            conn.execute(sql)
            conn.commit()
    except Exception as exc:
        print(f"[legal] seed skipped: {exc}")


@router.get("/api/legal/{doc_key}")
def get_legal_document(doc_key: str):
    key = doc_key.strip().lower()
    if key not in ("terms", "privacy"):
        raise HTTPException(status_code=404, detail="Document not found")
    db_url = os.environ.get("DATABASE_URL")
    if not db_url:
        raise HTTPException(status_code=500, detail="DATABASE_URL not configured")
    with psycopg.connect(db_url, row_factory=dict_row) as conn:
        row = conn.execute(
            """
            SELECT doc_key, title, version, body_html, updated_at
            FROM legal_documents
            WHERE doc_key = %s
            """,
            (key,),
        ).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Legal document not seeded")
    return {
        "key": row["doc_key"],
        "title": row["title"],
        "version": row["version"],
        "body": row["body_html"],
        "updated_at": row["updated_at"].isoformat() if row["updated_at"] else None,
    }
