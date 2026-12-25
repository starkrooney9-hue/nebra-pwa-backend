import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from sqlalchemy import text
from app.database import Base, engine
from app.routes import auth_routes, chat_routes, conversation_routes, file_routes, user_routes, voice_routes

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
settings = get_settings()

Base.metadata.create_all(bind=engine)
if engine.dialect.name == "postgresql":
    with engine.begin() as conn:
        conn.execute(text("ALTER TABLE users ALTER COLUMN email DROP NOT NULL"))
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS phone VARCHAR"))
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS password_hash VARCHAR"))
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS display_name VARCHAR"))
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()"))
        conn.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS ix_users_phone ON users (phone)"))
        conn.execute(text("ALTER TABLE user_preferences ADD COLUMN IF NOT EXISTS theme VARCHAR DEFAULT 'dark'"))
        conn.execute(text("ALTER TABLE user_preferences ADD COLUMN IF NOT EXISTS language VARCHAR DEFAULT 'en'"))
        conn.execute(text("ALTER TABLE user_preferences ADD COLUMN IF NOT EXISTS voice_name VARCHAR DEFAULT 'alloy'"))
        conn.execute(text("ALTER TABLE user_preferences ADD COLUMN IF NOT EXISTS speech_speed DOUBLE PRECISION DEFAULT 1.0"))
        conn.execute(text("ALTER TABLE user_preferences ADD COLUMN IF NOT EXISTS ai_tone VARCHAR DEFAULT 'helpful'"))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS email_verifications (
                email VARCHAR(255) PRIMARY KEY,
                otp_code VARCHAR(6) NOT NULL,
                expires_at TIMESTAMPTZ NOT NULL,
                created_at TIMESTAMPTZ DEFAULT NOW()
            )
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS phone_verifications (
                phone VARCHAR(32) PRIMARY KEY,
                otp_code VARCHAR(6) NOT NULL,
                expires_at TIMESTAMPTZ NOT NULL,
                created_at TIMESTAMPTZ DEFAULT NOW()
            )
        """))

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
@app.get("/api/health")
def health():
    return {"status": "ok", "service": settings.APP_NAME}


app.include_router(auth_routes.router)
app.include_router(chat_routes.router)
app.include_router(conversation_routes.router)
app.include_router(file_routes.router)
app.include_router(voice_routes.router)
app.include_router(user_routes.router)
from app import legal_routes
app.include_router(legal_routes.router)
legal_routes.seed_legal_documents()
