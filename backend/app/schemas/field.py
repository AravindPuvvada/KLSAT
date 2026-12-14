
from pydantic import BaseModel, Field, ConfigDict, field_validator


class ProjectFieldCreate(BaseModel):
    field_name: str = Field(min_length=1, max_length=100)

    @field_validator("field_name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Field name cannot be empty")
        return value


class ProjectFieldResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    field_id: int
    project_id: int
    field_name: str


class SelectedFieldUpdate(BaseModel):
    field_id: int | None = None
    field_name: str = Field(min_length=1, max_length=100)

    @field_validator("field_name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Field name cannot be empty")
        return value


class ProjectSettingsUpdate(BaseModel):
    selected_fields: list[SelectedFieldUpdate] = Field(
        default_factory=list,
        max_length=10
    )
