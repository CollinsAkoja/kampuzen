from datetime import datetime, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from .db import get_db
from .models import Session as SessionRecord
from .models import User
from .security import hash_session_token

bearer_scheme = HTTPBearer(auto_error=False)

CREDENTIALS_ERROR = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Valid authentication credentials are required.",
    headers={"WWW-Authenticate": "Bearer"},
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    if credentials is None:
        raise CREDENTIALS_ERROR

    record = db.scalar(
        select(SessionRecord).where(SessionRecord.token_hash == hash_session_token(credentials.credentials))
    )
    if record is None or record.revoked_at is not None:
        raise CREDENTIALS_ERROR

    expires_at = record.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if expires_at <= datetime.now(timezone.utc):
        raise CREDENTIALS_ERROR

    user = db.get(User, record.user_id)
    if user is None or user.status == "deleted":
        raise CREDENTIALS_ERROR
    return user
