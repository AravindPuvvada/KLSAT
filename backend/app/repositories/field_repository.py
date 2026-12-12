
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.field import ProjectField


class ProjectFieldRepository:

    def __init__(self, db: Session):
        self.db = db

    # Get a field belonging to a project
    def get_by_id(
        self, field_id: int, project_id: int
    ) -> ProjectField | None:
        statement = select(ProjectField).where(
            ProjectField.field_id == field_id,
            ProjectField.project_id == project_id
        )
        return self.db.scalar(statement)

    # Get all fields in a project
    def get_all_by_project(self, project_id: int) -> list[ProjectField]:
        statement = select(ProjectField).where(
            ProjectField.project_id == project_id
        )
        return list(self.db.scalars(statement).all())

    # Count existing fields in a project
    def count_by_project(self, project_id: int) -> int:
        statement = select(func.count()).select_from(ProjectField).where(
            ProjectField.project_id == project_id
        )
        return self.db.scalar(statement) or 0

    # Add a new field
    def add(self, field: ProjectField) -> ProjectField:
        self.db.add(field)
        self.db.flush()
        return field

    # Delete a field
    def delete(self, field: ProjectField) -> None:
        self.db.delete(field)
        self.db.flush()
