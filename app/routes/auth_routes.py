import re
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.auth import create_access_token, get_current_user, hash_password, verify_password
from app.database import get_db
from app.models import User, UserPreference
from app.schemas import LoginRequest, ProfileUpdateRequest, RegisterRequest, ResetPasswordRequest

router = APIRouter(prefix="/api/auth", tags=["auth"])



def _normalize_email(raw: str | None) -> str | None:
    if raw is None:
        return None
    cleaned = raw.strip().lower()
    return cleaned or None

def _normalize_phone(raw: str | None) -> str | None:
    if raw is None:
        return None
    digits_plus = re.sub(r"[\s\-().]", "", raw.strip())
    if not digits_plus:
        return None
    if digits_plus.startswith("00"):
        digits_plus = "+" + digits_plus[2:]
    if not digits_plus.startswith("+"):
        if digits_plus.startswith("256"):
            digits_plus = "+" + digits_plus
        elif digits_plus.startswith("0") and len(digits_plus) == 10:
            digits_plus = "+256" + digits_plus[1:]
        elif len(digits_plus) == 9:
            digits_plus = "+256" + digits_plus
        else:
            digits_plus = "+" + digits_plus
    if not re.fullmatch(r"\+[1-9][0-9]{7,14}", digits_plus):
        raise HTTPException(status_code=400, detail="Invalid phone number format.")
    return digits_plus

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    email = _normalize_email(payload.email)
    phone = _normalize_phone(payload.phone)
    if not email and not phone:
        raise HTTPException(status_code=400, detail="Provide an email or phone number.")
    if email and db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email is already registered.")
    if phone and db.query(User).filter(User.phone == phone).first():
        raise HTTPException(status_code=400, detail="Phone number is already registered.")
    user = User(
        email=email,
        phone=phone,
        display_name=(payload.display_name or "").strip() or "NEBRA User",
        password_hash=hash_password(payload.password),
    )
    db.add(user)
    db.flush()
    db.add(UserPreference(user_id=user.id))
    db.commit()
    db.refresh(user)
    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer",
        "user": {"id": user.id, "email": user.email, "phone": user.phone, "display_name": user.display_name},
    }


@router.post("/login")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    email = _normalize_email(payload.email)
    phone = _normalize_phone(payload.phone)
    if not email and not phone:
        raise HTTPException(status_code=400, detail="Provide an email or phone number.")
    query = db.query(User)
    if phone:
        user = query.filter(User.phone == phone).first()
    else:
        user = query.filter(User.email == email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer",
        "user": {"id": user.id, "email": user.email, "phone": user.phone, "display_name": user.display_name},
    }


@router.post("/logout")
def logout(current_user: User = Depends(get_current_user)):
    return {"status": "logged_out", "user_id": current_user.id}


@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {"id": current_user.id, "email": current_user.email, "display_name": current_user.display_name}


@router.patch("/me")
def update_profile(
    payload: ProfileUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if payload.display_name is not None:
        current_user.display_name = payload.display_name.strip() or current_user.display_name
    db.commit()
    db.refresh(current_user)
    return {"id": current_user.id, "email": current_user.email, "display_name": current_user.display_name}


@router.delete("/me")
def delete_account(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.delete(current_user)
    db.commit()
    return {"status": "deleted"}


@router.post("/reset-password")
def reset_password(payload: ResetPasswordRequest, db: Session = Depends(get_db)):
    email = payload.email.strip().lower()
    if len(payload.new_password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters.")
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Account not found.")
    user.password_hash = hash_password(payload.new_password)
    db.commit()
    return {"status": "password_reset", "email": user.email}

from datetime import datetime, timedelta, timezone
import os
import secrets
from pydantic import BaseModel, EmailStr
from sqlalchemy import text
import httpx

OTP_TTL_MINUTES = 10


class SendOTPRequest(BaseModel):
    email: EmailStr


class VerifyOTPRequest(BaseModel):
    email: EmailStr
    otp_code: str


def _send_otp_email(to_email: str, code: str) -> None:
    api_key = os.getenv("RESEND_API_KEY")
    from_email = os.getenv("OTP_FROM_EMAIL", "Nebra <noreply@nebra.app>")
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Email provider is not configured",
        )

    resp = httpx.post(
        "https://api.resend.com/emails",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "from": from_email,
            "to": [to_email],
            "subject": "Your Nebra verification code",
            "text": f"Your verification code is {code}. It expires in {OTP_TTL_MINUTES} minutes.",
        },
        timeout=15.0,
    )
    if resp.status_code >= 400:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to send verification email",
        )


@router.post("/send-otp")
def send_otp(payload: SendOTPRequest, db: Session = Depends(get_db)):
    email = _normalize_email(payload.email)
    if not email:
        raise HTTPException(status_code=400, detail="Provide a valid email.")

    code = f"{secrets.randbelow(1_000_000):06d}"
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=OTP_TTL_MINUTES)

    db.execute(
        text("""
            INSERT INTO email_verifications (email, otp_code, expires_at, created_at)
            VALUES (:email, :otp_code, :expires_at, NOW())
            ON CONFLICT (email) DO UPDATE SET
                otp_code = EXCLUDED.otp_code,
                expires_at = EXCLUDED.expires_at,
                created_at = NOW()
        """),
        {"email": email, "otp_code": code, "expires_at": expires_at},
    )
    db.commit()

    _send_otp_email(email, code)
    return {"status": "sent", "expires_in_seconds": OTP_TTL_MINUTES * 60}


@router.post("/verify-otp")
def verify_otp(payload: VerifyOTPRequest, db: Session = Depends(get_db)):
    email = _normalize_email(payload.email)
    code = payload.otp_code.strip()
    if not email:
        raise HTTPException(status_code=400, detail="Provide a valid email.")

    row = db.execute(
        text("""
            SELECT otp_code, expires_at
            FROM email_verifications
            WHERE email = :email
        """),
        {"email": email},
    ).mappings().first()

    if not row:
        raise HTTPException(status_code=400, detail="Invalid or expired code")

    expires_at = row["expires_at"]
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if datetime.now(timezone.utc) > expires_at:
        db.execute(text("DELETE FROM email_verifications WHERE email = :email"), {"email": email})
        db.commit()
        raise HTTPException(status_code=400, detail="Verification code has expired")

    if not secrets.compare_digest(row["otp_code"], code):
        raise HTTPException(status_code=400, detail="Invalid or expired code")

    db.execute(text("DELETE FROM email_verifications WHERE email = :email"), {"email": email})

    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(email=email, password_hash=hash_password(secrets.token_urlsafe(24)))
        db.add(user)

    db.commit()
    db.refresh(user)

    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "phone": user.phone,
            "display_name": user.display_name,
        },
    }


class SendPhoneOTPRequest(BaseModel):
    phone: str


class VerifyPhoneOTPRequest(BaseModel):
    phone: str
    otp_code: str


def _send_otp_sms(to_phone: str, code: str) -> None:
    import os
    username = os.getenv("AT_USERNAME", "").strip()
    api_key = os.getenv("AT_API_KEY", "").strip()
    if not username or not api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="SMS service is not configured.",
        )

    payload = {
        "username": username,
        "to": to_phone,
        "message": f"Your Nebra verification code is {code}. It expires in {OTP_TTL_MINUTES} minutes.",
    }
    sender_id = os.getenv("AT_SENDER_ID", "").strip()
    if sender_id:
        payload["from"] = sender_id

    resp = httpx.post(
        "https://api.africastalking.com/version1/messaging",
        headers={"apiKey": api_key, "Accept": "application/json"},
        data=payload,
        timeout=15.0,
    )
    if resp.status_code >= 400:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to send verification SMS",
        )


@router.post("/send-phone-otp")
def send_phone_otp(payload: SendPhoneOTPRequest, db: Session = Depends(get_db)):
    phone = _normalize_phone(payload.phone)
    if not phone:
        raise HTTPException(status_code=400, detail="Provide a valid phone number.")

    code = f"{secrets.randbelow(1_000_000):06d}"
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=OTP_TTL_MINUTES)

    db.execute(
        text("""
            INSERT INTO phone_verifications (phone, otp_code, expires_at, created_at)
            VALUES (:phone, :otp_code, :expires_at, NOW())
            ON CONFLICT (phone) DO UPDATE SET
                otp_code = EXCLUDED.otp_code,
                expires_at = EXCLUDED.expires_at,
                created_at = NOW()
        """),
        {"phone": phone, "otp_code": code, "expires_at": expires_at},
    )
    db.commit()

    _send_otp_sms(phone, code)
    return {"status": "sent", "expires_in_seconds": OTP_TTL_MINUTES * 60}


@router.post("/verify-phone-otp")
def verify_phone_otp(payload: VerifyPhoneOTPRequest, db: Session = Depends(get_db)):
    phone = _normalize_phone(payload.phone)
    code = payload.otp_code.strip()
    if not phone:
        raise HTTPException(status_code=400, detail="Provide a valid phone number.")

    row = db.execute(
        text("SELECT otp_code, expires_at FROM phone_verifications WHERE phone = :phone"),
        {"phone": phone},
    ).mappings().first()

    if not row:
        raise HTTPException(status_code=400, detail="Invalid or expired code")

    expires_at = row["expires_at"]
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if datetime.now(timezone.utc) > expires_at:
        db.execute(text("DELETE FROM phone_verifications WHERE phone = :phone"), {"phone": phone})
        db.commit()
        raise HTTPException(status_code=400, detail="Verification code has expired")

    if not secrets.compare_digest(row["otp_code"], code):
        raise HTTPException(status_code=400, detail="Invalid or expired code")

    db.execute(text("DELETE FROM phone_verifications WHERE phone = :phone"), {"phone": phone})

    user = db.query(User).filter(User.phone == phone).first()
    if not user:
        user = User(phone=phone, password_hash=hash_password(secrets.token_urlsafe(24)))
        db.add(user)

    db.commit()
    db.refresh(user)

    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "phone": user.phone,
            "display_name": user.display_name,
        },
    }
