
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


# Project creation request
class ProjectCreate(BaseModel):
    project_name: str = Field(min_length=1, max_length=150)


# Project update request
class ProjectUpdate(BaseModel):
    project_name: str = Field(min_length=1, max_length=150)


# Project information returned by the API
class ProjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    project_id: int
    user_id: int
    project_name: str
    created_at: datetime
