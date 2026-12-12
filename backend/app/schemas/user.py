
import re

from pydantic import BaseModel, Field, validator


# User registration request
class UserCreate(BaseModel):
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=8, max_length=128)
    phone_number: str | None = Field(default=None, max_length=20)
    gender: str | None = Field(default=None, max_length=30)

    @validator("email")
    def validate_email(cls, value):
        value = value.strip().lower()

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Invalid email address")

        return value


# User login request
class UserLogin(BaseModel):
    email: str
    password: str


# Safe user response (never expose password hash)
class UserResponse(BaseModel):
    user_id: int
    email: str
    phone_number: str | None
    gender: str | None
