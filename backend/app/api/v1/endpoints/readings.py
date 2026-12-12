
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.sensor import SensorReadingResponse
from app.services.sensor_service import (
    SensorReadingService,
    InvalidSensorFieldError
)
from app.api.dependencies import get_current_user


router = APIRouter(prefix="/projects", tags=["Sensor Readings"])


# Retrieve historical readings for a project field
@router.get(
    "/{project_id}/fields/{field_id}/readings",
    response_model=list[SensorReadingResponse]
)
def get_field_readings(
    project_id: int,
    field_id: int,
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return SensorReadingService(db).get_field_readings(
            project_id=project_id,
            user_id=current_user.user_id,
            field_id=field_id,
            limit=limit,
            offset=offset
        )

    except InvalidSensorFieldError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc
