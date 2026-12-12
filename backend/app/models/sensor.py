
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Double,
    ForeignKey,
    DateTime,
    Index,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class SensorReading(Base):
    __tablename__ = "sensor_readings"

    # Primary key
    reading_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    # Identifies the field receiving this reading
    field_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("project_fields.field_id", ondelete="CASCADE"),
        nullable=False
    )

    # Actual sensor value
    field_value: Mapped[float] = mapped_column(
        Double,
        nullable=False
    )

    # Automatically records reading time
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Improves historical reading queries
    __table_args__ = (
        Index("idx_readings_field_recorded", "field_id", "recorded_at"),
    )
