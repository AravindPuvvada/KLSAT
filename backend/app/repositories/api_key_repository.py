
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.api_key import ProjectAPIKey


class ProjectAPIKeyRepository:

    def __init__(self, db: Session):
        self.db = db

    # Find API key belonging to a project
    def get_by_project_id(
        self, project_id: int
    ) -> ProjectAPIKey | None:
        statement = select(ProjectAPIKey).where(
            ProjectAPIKey.project_id == project_id
        )
        return self.db.scalar(statement)

    # Find API key using its hash
    def get_by_hash(self, api_key_hash: str) -> ProjectAPIKey | None:
        statement = select(ProjectAPIKey).where(
            ProjectAPIKey.api_key_hash == api_key_hash
        )
        return self.db.scalar(statement)

    # Add a new project API key
    def add(self, api_key: ProjectAPIKey) -> ProjectAPIKey:
        self.db.add(api_key)
        self.db.flush()
        return api_key

    # Revoke an API key
    def deactivate(self, api_key: ProjectAPIKey) -> None:
        api_key.is_active = False
        self.db.flush()
