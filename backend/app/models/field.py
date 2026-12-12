
from sqlalchemy import BigInteger, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ProjectField(Base):
    __tablename__ = "project_fields"

    # Primary key
    field_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    # Identifies the parent project
    project_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("projects.project_id", ondelete="CASCADE"),
        nullable=False
    )

    # User-defined field name
    field_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Prevent duplicate field names within a project
    __table_args__ = (
        UniqueConstraint(
            "project_id",
            "field_name",
            name="uq_project_field_name"
        ),
    )
