
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.sensor import SensorReading


class SensorReadingRepository:

    def __init__(self, db: Session):
        self.db = db

    # Store a new sensor reading
    def add(self, reading: SensorReading) -> SensorReading:
        self.db.add(reading)
        self.db.flush()
        return reading

    # Retrieve readings for a specific field
    def get_by_field(
        self,
        field_id: int,
        limit: int = 100,
        offset: int = 0
    ) -> list[SensorReading]:

        statement = (
            select(SensorReading)
            .where(SensorReading.field_id == field_id)
            .order_by(
                SensorReading.recorded_at.desc(),
                SensorReading.reading_id.desc()
            )
            .limit(limit)
            .offset(offset)
        )

        return list(self.db.scalars(statement).all())

    # Retrieve the latest reading
    def get_latest_by_field(
        self, field_id: int
    ) -> SensorReading | None:

        statement = (
            select(SensorReading)
            .where(SensorReading.field_id == field_id)
            .order_by(SensorReading.recorded_at.desc())
            .limit(1)
        )

        return self.db.scalar(statement)
