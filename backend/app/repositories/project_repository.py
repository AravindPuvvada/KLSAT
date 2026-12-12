
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project


class ProjectRepository:

    def __init__(self, db: Session):
        self.db = db

    # Lock project row during field creation
    def get_by_id_for_update(
        self, project_id: int, user_id: int
    ) -> Project | None:

        statement = (
            select(Project)
            .where(
                Project.project_id == project_id,
                Project.user_id == user_id
            )
            .with_for_update()
        )

        return self.db.scalar(statement)

    # Get a project belonging to a specific user
    def get_by_id(self, project_id: int, user_id: int) -> Project | None:
        statement = select(Project).where(
            Project.project_id == project_id,
            Project.user_id == user_id
        )
        return self.db.scalar(statement)

    # Get all projects belonging to a user
    def get_all_by_user(self, user_id: int) -> list[Project]:
        statement = (
            select(Project)
            .where(Project.user_id == user_id)
            .order_by(Project.created_at.desc())
        )
        return list(self.db.scalars(statement).all())

    # Add a new project
    def add(self, project: Project) -> Project:
        self.db.add(project)
        self.db.flush()
        return project

    # Delete a project
    def delete(self, project: Project) -> None:
        self.db.delete(project)
        self.db.flush()
