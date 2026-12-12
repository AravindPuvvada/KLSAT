
from sqlalchemy.orm import Session

from app.models.sensor import SensorReading
from app.schemas.sensor import SensorReadingCreate

from app.repositories.field_repository import ProjectFieldRepository
from app.repositories.sensor_repository import SensorReadingRepository
from app.repositories.project_repository import ProjectRepository

from app.services.api_key_service import APIKeyService


class InvalidSensorFieldError(Exception):
    pass


class SensorReadingService:

    def __init__(self, db: Session):
        self.db = db
        self.api_key_service = APIKeyService(db)
        self.field_repository = ProjectFieldRepository(db)
        self.reading_repository = SensorReadingRepository(db)
        self.project_repository = ProjectRepository(db)

    # Validate and store an incoming sensor reading
    def create_reading(
        self,
        payload: SensorReadingCreate
    ) -> SensorReading:

        try:
            api_key = self.api_key_service.validate_key(
                payload.api_key
            )

            field = self.field_repository.get_by_id(
                payload.field_id,
                api_key.project_id
            )

            if not field:
                raise InvalidSensorFieldError(
                    "Field does not belong to this project"
                )

            reading = SensorReading(
                field_id=payload.field_id,
                field_value=payload.field_value
            )

            self.reading_repository.add(reading)

            self.db.commit()
            self.db.refresh(reading)

            return reading

        except Exception:
            self.db.rollback()
            raise

    # Retrieve historical readings
    def get_field_readings(
        self,
        project_id: int,
        user_id: int,
        field_id: int,
        limit: int = 100,
        offset: int = 0
    ) -> list[SensorReading]:

        project = self.project_repository.get_by_id(
            project_id, user_id
        )

        if not project:
            raise InvalidSensorFieldError("Project not found")

        field = self.field_repository.get_by_id(
            field_id, project_id
        )

        if not field:
            raise InvalidSensorFieldError("Field not found")

        return self.reading_repository.get_by_field(
            field_id, limit, offset
        )
