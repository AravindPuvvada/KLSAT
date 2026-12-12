
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


# MQTT message received from ESP32
class SensorReadingCreate(BaseModel):
    api_key: str = Field(min_length=1)
    field_id: int = Field(gt=0)
    field_value: float


# Reading information returned by the API
class SensorReadingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    reading_id: int
    field_id: int
    field_value: float
    recorded_at: datetime
