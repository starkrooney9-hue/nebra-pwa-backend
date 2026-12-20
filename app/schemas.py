from typing import Optional
from pydantic import BaseModel


class RegisterRequest(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
    password: str
    display_name: Optional[str] = None


class LoginRequest(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
    password: str


class ProfileUpdateRequest(BaseModel):
    display_name: Optional[str] = None


class ChatRequest(BaseModel):
    conversation_id: Optional[int] = None
    content: Optional[str] = None
    attachment_id: Optional[int] = None
    client_request_id: Optional[str] = None


class FeedbackRequest(BaseModel):
    feedback: str


class MessageEditRequest(BaseModel):
    content: str


class ConversationRenameRequest(BaseModel):
    title: str


class ConversationSaveRequest(BaseModel):
    is_saved: bool


class VoiceTurnRequest(BaseModel):
    conversation_id: Optional[int] = None
    transcript: Optional[str] = None
    speak_reply: Optional[bool] = False


class PreferencesUpdateRequest(BaseModel):
    theme: Optional[str] = None
    language: Optional[str] = None
    voice_name: Optional[str] = None
    speech_speed: Optional[float] = None
    ai_tone: Optional[str] = None
    notifications_enabled: Optional[bool] = None
    save_history: Optional[bool] = None


class ResetPasswordRequest(BaseModel):
    email: str
    new_password: str
    reset_code: Optional[str] = None
