
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    ForeignKey,
    DateTime,
    Boolean,
    func,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ProjectAPIKey(Base):
    __tablename__ = "project_api_keys"

    # Primary key
    key_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    # Each project can have only one active key record
    project_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("projects.project_id", ondelete="CASCADE"),
        unique=True,
        nullable=False
    )

    # Stores the SHA-256 hash, never the original API key
    api_key_hash: Mapped[str] = mapped_column(
        String(64),
        unique=True,
        nullable=False
    )

    # Key creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Controls whether the key can authenticate requests
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        server_default=text("TRUE"),
        nullable=False
    )
