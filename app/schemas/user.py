from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, field_validator


class UserBase(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None

    @field_validator("password")
    def validate_password(cls, value: str) -> str:
        if len(value) < 8:
            raise ValueError("密码长度至少需要8位")
        if not any(c.isupper() for c in value):
            raise ValueError("密码需要包含至少一个大写字母")
        if not any(c.islower() for c in value):
            raise ValueError("密码需要包含至少一个小写字母")
        if not any(c.isdigit() for c in value):
            raise ValueError("密码需要包含至少一个数字")
        return value


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    password: Optional[str] = None

    @field_validator("password")
    def validate_password(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        if len(value) < 8:
            raise ValueError("密码长度至少需要8位")
        if not any(c.isupper() for c in value):
            raise ValueError("密码需要包含至少一个大写字母")
        if not any(c.islower() for c in value):
            raise ValueError("密码需要包含至少一个小写字母")
        if not any(c.isdigit() for c in value):
            raise ValueError("密码需要包含至少一个数字")
        return value


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class User(UserBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenPayload(BaseModel):
    sub: Optional[int] = None
