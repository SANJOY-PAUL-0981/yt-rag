# Auth request and response models
from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator


class SignupRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

    @field_validator("password")
    @classmethod
    def within_bcrypt_limit(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("password must be at most 72 bytes")
        return value


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)


class UserOut(BaseModel):
    id: str
    email: str


class SignupResponse(BaseModel):
    message: str
    user: UserOut
    expires_at: datetime
    access_token: str


class LoginResponse(BaseModel):
    message: str
    user: UserOut
    expires_at: datetime
    access_token: str


class MessageResponse(BaseModel):
    message: str
