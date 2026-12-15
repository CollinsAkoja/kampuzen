from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import and_, or_, select
from sqlalchemy.orm import Session

from ..db import get_db
from ..deps import get_current_user
from ..models import Alias, AuditLog, MessageRequest, PublicProfile, User
from ..schemas import MessageRequestAction, MessageRequestCreate, MessageRequestOut

router = APIRouter(prefix="/api/v1/messages", tags=["messages"])
MAX_PENDING_REQUESTS = 20


def _audit(db: Session, user: User, action: str, target_id: str) -> None:
    db.add(AuditLog(university_id=user.university_id, actor_user_id=user.id, action=action, target_type="message_request", target_id=target_id))


def _handles(db: Session, record: MessageRequest) -> MessageRequestOut:
    sender_alias = db.scalar(select(Alias).join(PublicProfile, Alias.profile_id == PublicProfile.id).where(PublicProfile.user_id == record.sender_user_id))
    recipient_alias = db.scalar(select(Alias).join(PublicProfile, Alias.profile_id == PublicProfile.id).where(PublicProfile.user_id == record.recipient_user_id))
    return MessageRequestOut(
        id=record.id,
        sender_handle=sender_alias.handle if sender_alias else "unavailable",
        recipient_handle=recipient_alias.handle if recipient_alias else "unavailable",
        body=record.body,
        status=record.status,
        created_at=record.created_at,
        responded_at=record.responded_at,
    )


@router.post("/requests", response_model=MessageRequestOut, status_code=status.HTTP_201_CREATED)
def create_request(payload: MessageRequestCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> MessageRequestOut:
    recipient_alias = db.scalar(
        select(Alias).join(PublicProfile, Alias.profile_id == PublicProfile.id).join(User, PublicProfile.user_id == User.id).where(
            Alias.handle == payload.recipient_handle,
            Alias.is_active.is_(True),
            User.status != "deleted",
        )
    )
    if recipient_alias is None:
        raise HTTPException(status_code=404, detail="That public profile is not available.")
    recipient_profile = db.get(PublicProfile, recipient_alias.profile_id)
    recipient = db.get(User, recipient_profile.user_id) if recipient_profile else None
    if recipient is None or recipient.university_id != user.university_id:
        raise HTTPException(status_code=403, detail="Message requests are limited to your university community.")
    if recipient.id == user.id:
        raise HTTPException(status_code=400, detail="You cannot send a request to yourself.")

    blocked = db.scalar(select(MessageRequest).where(
        MessageRequest.sender_user_id == user.id,
        MessageRequest.recipient_user_id == recipient.id,
        MessageRequest.status == "blocked",
    ))
    if blocked:
        raise HTTPException(status_code=403, detail="This profile has blocked further requests from your account.")
    duplicate = db.scalar(select(MessageRequest).where(
        MessageRequest.sender_user_id == user.id,
        MessageRequest.recipient_user_id == recipient.id,
        MessageRequest.status == "pending",
    ))
    if duplicate:
        raise HTTPException(status_code=409, detail="You already have a pending request with this profile.")
    count = len(db.scalars(select(MessageRequest.id).where(MessageRequest.sender_user_id == user.id, MessageRequest.status == "pending")).all())
    if count >= MAX_PENDING_REQUESTS:
            raise HTTPException(status_code=429, detail="Please resolve some pending requests before sending more.")

    record = MessageRequest(sender_user_id=user.id, recipient_user_id=recipient.id, body=payload.body)
    db.add(record)
    db.flush()
    _audit(db, user, "message.request_created", record.id)
    db.commit()
    db.refresh(record)
    return _handles(db, record)


@router.get("/requests", response_model=list[MessageRequestOut])
def list_requests(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[MessageRequestOut]:
    records = db.scalars(select(MessageRequest).where(or_(MessageRequest.sender_user_id == user.id, MessageRequest.recipient_user_id == user.id)).order_by(MessageRequest.created_at.desc()).limit(100)).all()
    return [_handles(db, record) for record in records]


@router.patch("/requests/{request_id}", response_model=MessageRequestOut)
def act_on_request(request_id: str, payload: MessageRequestAction, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> MessageRequestOut:
    record = db.scalar(select(MessageRequest).where(MessageRequest.id == request_id, MessageRequest.recipient_user_id == user.id))
    if record is None:
        raise HTTPException(status_code=404, detail="Message request not found.")
    if record.status != "pending":
        raise HTTPException(status_code=409, detail="This request has already been resolved.")
    record.status = "accepted" if payload.action == "accept" else "declined" if payload.action == "decline" else "blocked"
    record.responded_at = datetime.now(timezone.utc)
    _audit(db, user, f"message.request_{payload.action}", record.id)
    db.commit()
    db.refresh(record)
    return _handles(db, record)
