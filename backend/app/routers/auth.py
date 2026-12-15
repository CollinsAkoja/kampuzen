from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..deps import get_current_user
from ..models import PrivateIdentity, Session as SessionRecord, University, User, VerificationRecord
from ..schemas import LoginRequest, RegisterRequest, TokenResponse, UserOut
from ..security import hash_password, hash_session_token, new_session_token, verify_password

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

SESSION_LIFETIME = timedelta(hours=12)


def _issue_session(db: Session, user: User) -> TokenResponse:
    token = new_session_token()
    expires_at = datetime.now(timezone.utc) + SESSION_LIFETIME
    db.add(SessionRecord(user_id=user.id, token_hash=hash_session_token(token), expires_at=expires_at))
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

    db.add(
        PrivateIdentity(
            user_id=user.id,
            legal_name=payload.legal_name,
            matriculation_reference=payload.matriculation_reference,
            verified_email=payload.email.lower(),
        )
    )
    db.add(VerificationRecord(user_id=user.id, method="manual_review", status="pending"))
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
    return _issue_session(db, user)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    response: Response,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    sessions = db.scalars(select(SessionRecord).where(SessionRecord.user_id == user.id, SessionRecord.revoked_at.is_(None))).all()
    now = datetime.now(timezone.utc)
    for record in sessions:
        record.revoked_at = now
    db.commit()
    response.status_code = status.HTTP_204_NO_CONTENT
    return response


@router.get("/me", response_model=UserOut)
def read_me(user: User = Depends(get_current_user)) -> User:
    return user
