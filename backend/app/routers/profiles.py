from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..deps import get_current_user
from ..models import Alias, PublicProfile, University, User
from ..schemas import PrivacyUpdate, ProfileCreate, PublicProfileOut

router = APIRouter(prefix="/api/v1/profiles", tags=["profiles"])


def _public_view(profile: PublicProfile, alias: Alias, university_slug: str) -> PublicProfileOut:
    return PublicProfileOut(
        handle=alias.handle,
        bio=profile.bio,
        visibility_mode=profile.visibility_mode,
        university_slug=university_slug,
        created_at=profile.created_at,
    )


@router.post("", response_model=PublicProfileOut, status_code=status.HTTP_201_CREATED)
def create_profile(
    payload: ProfileCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PublicProfileOut:
    if db.scalar(select(PublicProfile).where(PublicProfile.user_id == user.id)) is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This account already has a public profile.")
    if db.scalar(select(Alias).where(Alias.handle == payload.handle)) is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="That alias is already taken.")

    profile = PublicProfile(user_id=user.id, bio=payload.bio, visibility_mode=payload.visibility_mode)
    db.add(profile)
    db.flush()
    alias = Alias(profile_id=profile.id, handle=payload.handle)
    db.add(alias)
    db.commit()
    db.refresh(profile)
    db.refresh(alias)

    university = db.get(University, user.university_id)
    return _public_view(profile, alias, university.slug if university else "")


@router.get("/me", response_model=PublicProfileOut)
def read_my_profile(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PublicProfileOut:
    profile = db.scalar(select(PublicProfile).where(PublicProfile.user_id == user.id))
    if profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No public profile exists for this account.")
    alias = db.scalar(select(Alias).where(Alias.profile_id == profile.id))
    if alias is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No alias exists for this account.")
    university = db.get(University, user.university_id)
    return _public_view(profile, alias, university.slug if university else "")


@router.patch("/me/privacy", response_model=PublicProfileOut)
def update_privacy(
    payload: PrivacyUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PublicProfileOut:
    profile = db.scalar(select(PublicProfile).where(PublicProfile.user_id == user.id))
    if profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No public profile exists for this account.")
    profile.visibility_mode = payload.visibility_mode
    db.commit()
    db.refresh(profile)
    alias = db.scalar(select(Alias).where(Alias.profile_id == profile.id))
    university = db.get(University, user.university_id)
    return _public_view(profile, alias, university.slug if university else "")


@router.get("/{handle}", response_model=PublicProfileOut)
def read_public_profile(handle: str, db: Session = Depends(get_db)) -> PublicProfileOut:
    alias = db.scalar(select(Alias).where(Alias.handle == handle.lower(), Alias.is_active.is_(True)))
    if alias is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found.")
    profile = db.get(PublicProfile, alias.profile_id)
    if profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found.")
    user = db.get(User, profile.user_id)
    university = db.get(University, user.university_id) if user else None
    return _public_view(profile, alias, university.slug if university else "")
