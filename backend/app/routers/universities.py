from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import University
from ..schemas import UniversityOut

router = APIRouter(prefix="/api/v1/universities", tags=["universities"])


@router.get("", response_model=list[UniversityOut])
def list_universities(db: Session = Depends(get_db)) -> list[University]:
    return list(db.scalars(select(University).order_by(University.name)))
