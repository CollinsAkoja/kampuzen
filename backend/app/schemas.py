from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

VisibilityMode = Literal["open", "pseudonymous", "anonymous"]
VerificationMethod = Literal["email_domain", "manual_review", "institutional_api"]


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=10, max_length=128)
    university_slug: str = Field(min_length=2, max_length=80)
    legal_name: str = Field(min_length=2, max_length=200)
    matriculation_reference: str | None = Field(default=None, max_length=120)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str
    device_name: str = Field(default="Web browser", min_length=2, max_length=120)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime


class SessionOut(BaseModel):
    id: str
    device_name: str
    expires_at: datetime
    revoked_at: datetime | None


class PasswordResetRequest(BaseModel):
    email: EmailStr


class PasswordResetConfirm(BaseModel):
    token: str = Field(min_length=20, max_length=200)
    new_password: str = Field(min_length=10, max_length=128)


class AccountDeleteRequest(BaseModel):
    password: str


class UniversityOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    slug: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    email: EmailStr
    status: str
    university_id: str
    created_at: datetime


class VerificationCreate(BaseModel):
    method: VerificationMethod = "manual_review"


class VerificationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    method: str
    status: str
    created_at: datetime


class ProfileCreate(BaseModel):
    handle: str = Field(min_length=3, max_length=30)
    bio: str | None = Field(default=None, max_length=280)
    visibility_mode: VisibilityMode = "pseudonymous"

    @field_validator("handle")
    @classmethod
    def normalize_handle(cls, value: str) -> str:
        handle = value.strip().lower()
        if not handle.replace("-", "").replace("_", "").isalnum():
            raise ValueError("handle may contain only letters, numbers, hyphens, and underscores")
        if handle != value.strip().lower():
            return handle
        return handle


class PrivacyUpdate(BaseModel):
    visibility_mode: VisibilityMode


class PublicProfileOut(BaseModel):
    handle: str
    bio: str | None
    visibility_mode: str
    university_slug: str
    created_at: datetime


class MessageRequestCreate(BaseModel):
    recipient_handle: str = Field(min_length=3, max_length=40)
    body: str = Field(min_length=1, max_length=500)

    @field_validator("recipient_handle")
    @classmethod
    def normalize_recipient_handle(cls, value: str) -> str:
        return value.strip().lower()

    @field_validator("body")
    @classmethod
    def normalize_body(cls, value: str) -> str:
        body = value.strip()
        if not body:
            raise ValueError("message request body cannot be empty")
        return body


class MessageRequestAction(BaseModel):
    action: Literal["accept", "decline", "block"]


class MessageRequestOut(BaseModel):
    id: str
    sender_handle: str
    recipient_handle: str
    body: str
    status: str
    created_at: datetime
    responded_at: datetime | None
