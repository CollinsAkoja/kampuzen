from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..config import get_settings
from ..db import get_db
from ..deps import get_current_user
from ..models import AuditLog, Device, PrivateIdentity, PasswordResetToken, Session as SessionRecord, University, User, VerificationRecord
from ..schemas import AccountDeleteRequest, LoginRequest, PasswordResetConfirm, PasswordResetRequest, RegisterRequest, SessionOut, TokenResponse, UserOut
from ..security import hash_password, hash_reset_token, hash_session_token, new_reset_token, new_session_token, verify_password

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])
SESSION_LIFETIME = timedelta(hours=12)
RESET_LIFETIME = timedelta(minutes=30)


def _audit(db: Session, user: User | None, action: str, target_type: str, target_id: str | None = None) -> None:
    db.add(AuditLog(university_id=user.university_id if user else None, actor_user_id=user.id if user else None, action=action, target_type=target_type, target_id=target_id))


def _issue_session(db: Session, user: User, device_name: str) -> TokenResponse:
    token = new_session_token()
    expires_at = datetime.now(timezone.utc) + SESSION_LIFETIME
    device = Device(user_id=user.id, name=device_name)
    db.add(device)
    db.flush()
    db.add(SessionRecord(user_id=user.id, device_id=device.id, token_hash=hash_session_token(token), expires_at=expires_at))
    _audit(db, user, "auth.session_created", "session")
    db.commit()
    return TokenResponse(access_token=token, expires_at=expires_at)


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)) -> User:
    university = db.scalar(select(University).where(University.slug == payload.university_slug.lower()))
    if university is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Unknown university.")
    existing = db.scalar(select(User).where(User.email == payload.email.lower()))
    if existing is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="An account already exists for this email.")
    user = User(university_id=university.id, email=payload.email.lower(), password_hash=hash_password(payload.password))
    db.add(user)
    db.flush()
    db.add(PrivateIdentity(user_id=user.id, legal_name=payload.legal_name, matriculation_reference=payload.matriculation_reference, verified_email=payload.email.lower()))
    db.add(VerificationRecord(user_id=user.id, method="manual_review", status="pending"))
    _audit(db, user, "identity.account_created", "user", user.id)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)) -> TokenResponse:
    user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if user is None or not user.password_hash or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    if user.status == "deleted":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="This account has been deleted.")
    return _issue_session(db, user, payload.device_name)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(response: Response, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Response:
    sessions = db.scalars(select(SessionRecord).where(SessionRecord.user_id == user.id, SessionRecord.revoked_at.is_(None))).all()
    now = datetime.now(timezone.utc)
    for record in sessions:
        record.revoked_at = now
    _audit(db, user, "auth.sessions_revoked", "user", user.id)
    db.commit()
    response.status_code = status.HTTP_204_NO_CONTENT
    return response


@router.get("/sessions", response_model=list[SessionOut])
def list_sessions(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[SessionOut]:
    rows = db.execute(select(SessionRecord, Device).join(Device, SessionRecord.device_id == Device.id, isouter=True).where(SessionRecord.user_id == user.id).order_by(SessionRecord.expires_at.desc())).all()
    return [SessionOut(id=record.id, device_name=device.name if device else "Unknown device", expires_at=record.expires_at, revoked_at=record.revoked_at) for record, device in rows]


@router.delete("/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def revoke_session(session_id: str, response: Response, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Response:
    record = db.scalar(select(SessionRecord).where(SessionRecord.id == session_id, SessionRecord.user_id == user.id))
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found.")
    record.revoked_at = datetime.now(timezone.utc)
    _audit(db, user, "auth.session_revoked", "session", record.id)
    db.commit()
    response.status_code = status.HTTP_204_NO_CONTENT
    return response


@router.post("/password-reset/request", status_code=status.HTTP_202_ACCEPTED)
def request_password_reset(payload: PasswordResetRequest, db: Session = Depends(get_db)) -> dict[str, str]:
    user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if user is not None and user.status != "deleted":
        raw_token = new_reset_token()
        db.add(PasswordResetToken(user_id=user.id, token_hash=hash_reset_token(raw_token), expires_at=datetime.now(timezone.utc) + RESET_LIFETIME))
        _audit(db, user, "auth.password_reset_requested", "user", user.id)
        db.commit()
        # Delivery is intentionally not implemented here; an email connector will consume the hashed token flow.
    return {"detail": "If an account exists, password recovery instructions will be sent."}


@router.post("/password-reset/confirm", status_code=status.HTTP_204_NO_CONTENT)
def confirm_password_reset(payload: PasswordResetConfirm, response: Response, db: Session = Depends(get_db)) -> Response:
    reset = db.scalar(select(PasswordResetToken).where(PasswordResetToken.token_hash == hash_reset_token(payload.token), PasswordResetToken.used_at.is_(None)))
    now = datetime.now(timezone.utc)
    if reset is None or reset.expires_at.replace(tzinfo=timezone.utc) <= now:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="This reset link is invalid or expired.")
    user = db.get(User, reset.user_id)
    if user is None or user.status == "deleted":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="This reset link is invalid or expired.")
    user.password_hash = hash_password(payload.new_password)
    reset.used_at = now
    for session in db.scalars(select(SessionRecord).where(SessionRecord.user_id == user.id, SessionRecord.revoked_at.is_(None))).all():
        session.revoked_at = now
    _audit(db, user, "auth.password_reset_completed", "user", user.id)
    db.commit()
    response.status_code = status.HTTP_204_NO_CONTENT
    return response


@router.delete("/account", status_code=status.HTTP_204_NO_CONTENT)
def delete_account(payload: AccountDeleteRequest, response: Response, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Response:
    if not user.password_hash or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Current password is required.")
    now = datetime.now(timezone.utc)
    user.status = "deleted"
    user.password_hash = None
    if user.private_identity:
        user.private_identity.legal_name = None
        user.private_identity.matriculation_reference = None
        user.private_identity.verified_email = None
    if user.public_profile and user.public_profile.alias:
        user.public_profile.alias.is_active = False
    for session in db.scalars(select(SessionRecord).where(SessionRecord.user_id == user.id, SessionRecord.revoked_at.is_(None))).all():
        session.revoked_at = now
    for device in db.scalars(select(Device).where(Device.user_id == user.id, Device.revoked_at.is_(None))).all():
        device.revoked_at = now
    _audit(db, user, "identity.account_deleted", "user", user.id)
    db.commit()
    response.status_code = status.HTTP_204_NO_CONTENT
    return response


@router.get("/me", response_model=UserOut)
def read_me(user: User = Depends(get_current_user)) -> User:
    return user
