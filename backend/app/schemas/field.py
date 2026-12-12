
from pydantic import BaseModel, Field, ConfigDict


# Field creation request
class ProjectFieldCreate(BaseModel):
    field_name: str = Field(min_length=1, max_length=100)


# Field information returned by the API
class ProjectFieldResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    field_id: int
    project_id: int
    field_name: str
