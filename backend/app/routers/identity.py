from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..deps import get_current_user
from ..models import User, VerificationRecord
from ..schemas import VerificationCreate, VerificationOut

router = APIRouter(prefix="/api/v1/identity", tags=["identity"])


@router.get("/verification", response_model=list[VerificationOut])
def list_verification_records(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[VerificationRecord]:
    return list(
        db.scalars(
            select(VerificationRecord)
            .where(VerificationRecord.user_id == user.id)
            .order_by(VerificationRecord.created_at.desc())
        )
    )


@router.post("/verification", response_model=VerificationOut, status_code=status.HTTP_201_CREATED)
def submit_verification(
    payload: VerificationCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> VerificationRecord:
    record = VerificationRecord(user_id=user.id, method=payload.method, status="pending")
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
