
from datetime import datetime

from sqlalchemy import BigInteger, String, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Project(Base):
    __tablename__ = "projects"

    # Primary key
    project_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    # Identifies the project owner
    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Project name
    project_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Automatically records project creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
