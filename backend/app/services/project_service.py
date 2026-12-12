
from sqlalchemy.orm import Session

from app.models.project import Project
from app.repositories.project_repository import ProjectRepository


class ProjectNotFoundError(Exception):
    pass


class ProjectService:

    def __init__(self, db: Session):
        self.db = db
        self.project_repository = ProjectRepository(db)

    # Create a project for a user
    def create_project(self, user_id: int, project_name: str) -> Project:
        project = Project(
            user_id=user_id,
            project_name=project_name.strip()
        )

        try:
            self.project_repository.add(project)
            self.db.commit()
            self.db.refresh(project)
            return project

        except Exception:
            self.db.rollback()
            raise

    # Retrieve all projects belonging to a user
    def get_user_projects(self, user_id: int) -> list[Project]:
        return self.project_repository.get_all_by_user(user_id)

    # Retrieve a specific user's project
    def get_project(self, project_id: int, user_id: int) -> Project:
        project = self.project_repository.get_by_id(
            project_id, user_id
        )

        if not project:
            raise ProjectNotFoundError("Project not found")

        return project

    # Rename an existing project
    def update_project(
        self,
        project_id: int,
        user_id: int,
        project_name: str
    ) -> Project:

        project = self.get_project(project_id, user_id)

        try:
            project.project_name = project_name.strip()
            self.db.commit()
            self.db.refresh(project)
            return project

        except Exception:
            self.db.rollback()
            raise

    # Delete a project and its associated data
    def delete_project(self, project_id: int, user_id: int) -> None:
        project = self.get_project(project_id, user_id)

        try:
            self.project_repository.delete(project)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise

    
