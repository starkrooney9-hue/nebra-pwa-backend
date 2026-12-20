import re
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.auth import create_access_token, get_current_user, hash_password, verify_password
from app.database import get_db
from app.models import User, UserPreference
from app.schemas import LoginRequest, ProfileUpdateRequest, RegisterRequest, ResetPasswordRequest

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED)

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
