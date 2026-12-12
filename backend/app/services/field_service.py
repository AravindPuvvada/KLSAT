
from sqlalchemy.orm import Session

from app.models.field import ProjectField
from app.repositories.field_repository import ProjectFieldRepository
from app.repositories.project_repository import ProjectRepository


class ProjectNotFoundError(Exception):
    pass


class FieldNotFoundError(Exception):
    pass


class FieldLimitExceededError(Exception):
    pass


class DuplicateFieldNameError(Exception):
    pass


class ProjectFieldService:

    MAX_FIELDS_PER_PROJECT = 10

    def __init__(self, db: Session):
        self.db = db
        self.field_repository = ProjectFieldRepository(db)
        self.project_repository = ProjectRepository(db)

    # Create a field inside a project
    def create_field(
        self,
        project_id: int,
        user_id: int,
        field_name: str
    ) -> ProjectField:

        try:
            # Lock project during field creation
            project = self.project_repository.get_by_id_for_update(
                project_id, user_id
            )

            if not project:
                raise ProjectNotFoundError("Project not found")

            field_name = field_name.strip()

            if not field_name:
                raise ValueError("Field name cannot be empty")

            # Enforce maximum field limit
            count = self.field_repository.count_by_project(project_id)

            if count >= self.MAX_FIELDS_PER_PROJECT:
                raise FieldLimitExceededError(
                    "A project can have a maximum of 10 fields"
                )

            # Prevent duplicate field names
            existing_fields = self.field_repository.get_all_by_project(
                project_id
            )

            if any(
                field.field_name.casefold() == field_name.casefold()
                for field in existing_fields
            ):
                raise DuplicateFieldNameError(
                    "Field name already exists"
                )

            field = ProjectField(
                project_id=project_id,
                field_name=field_name
            )

            self.field_repository.add(field)

            self.db.commit()
            self.db.refresh(field)

            return field

        except Exception:
            self.db.rollback()
            raise

    # Retrieve all fields belonging to a project
    def get_project_fields(
        self,
        project_id: int,
        user_id: int
    ) -> list[ProjectField]:

        project = self.project_repository.get_by_id(
            project_id, user_id
        )

        if not project:
            raise ProjectNotFoundError("Project not found")

        return self.field_repository.get_all_by_project(project_id)

    # Delete a field and its associated readings
    def delete_field(
        self,
        field_id: int,
        project_id: int,
        user_id: int
    ) -> None:

        project = self.project_repository.get_by_id(
            project_id, user_id
        )

        if not project:
            raise ProjectNotFoundError("Project not found")

        field = self.field_repository.get_by_id(
            field_id, project_id
        )

        if not field:
            raise FieldNotFoundError("Field not found")

        try:
            self.field_repository.delete(field)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise
