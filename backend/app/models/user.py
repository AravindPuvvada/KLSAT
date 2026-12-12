
from sqlalchemy import BigInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    # Primary key
    user_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    # Unique email for registration and login
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    # Stores the securely hashed password
    password_hash: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Optional user information
    phone_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    gender: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )
