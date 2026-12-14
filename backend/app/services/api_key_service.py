
import secrets
import hashlib
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.api_key import ProjectAPIKey
from app.repositories.api_key_repository import ProjectAPIKeyRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.field_repository import ProjectFieldRepository
from app.schemas.api_key import APIKeyGenerated


class ProjectNotFoundError(Exception):
    pass


class APIKeyNotFoundError(Exception):
    pass


class InvalidAPIKeyError(Exception):
    pass


class NoFieldsSelectedError(Exception):
    pass


class APIKeyService:

    def __init__(self, db: Session):
        self.db = db
        self.api_key_repository = ProjectAPIKeyRepository(db)
        self.project_repository = ProjectRepository(db)
        self.field_repository = ProjectFieldRepository(db)

    # Generate a secure 256-bit project API key
    def generate_key(self, project_id: int, user_id: int) -> APIKeyGenerated:

        try:
            project = self.project_repository.get_by_id_for_update(
                project_id, user_id
            )

            if not project:
                raise ProjectNotFoundError("Project not found")

            # Ensure at least one field is selected
            selected_fields = self.field_repository.get_all_by_project(
                project_id
            )

            if not selected_fields:
                raise NoFieldsSelectedError(
                    "Select at least one field before generating an API key"
                )

            # Generate original key and SHA-256 hash
            raw_key = secrets.token_urlsafe(32)
            key_hash = hashlib.sha256(raw_key.encode()).hexdigest()

            existing_key = self.api_key_repository.get_by_project_id(
                project_id
            )

            if existing_key:
                existing_key.api_key_hash = key_hash
                existing_key.is_active = True
                existing_key.created_at = datetime.now(timezone.utc)

            else:
                existing_key = ProjectAPIKey(
                    project_id=project_id,
                    api_key_hash=key_hash
                )
                self.api_key_repository.add(existing_key)

            self.db.commit()
            self.db.refresh(existing_key)

            # Return original key only once
            return APIKeyGenerated(
                project_id=project_id,
                api_key=raw_key,
                created_at=existing_key.created_at
            )

        except Exception:
            self.db.rollback()
            raise

    # Validate an incoming project API key
    def validate_key(self, raw_key: str) -> ProjectAPIKey:

        key_hash = hashlib.sha256(raw_key.encode()).hexdigest()

        api_key = self.api_key_repository.get_by_hash(key_hash)

        if not api_key or not api_key.is_active:
            raise InvalidAPIKeyError("Invalid or inactive API key")

        return api_key

    # Revoke a project's API key
    def revoke_key(self, project_id: int, user_id: int) -> None:

        project = self.project_repository.get_by_id(
            project_id, user_id
        )

        if not project:
            raise ProjectNotFoundError("Project not found")

        api_key = self.api_key_repository.get_by_project_id(project_id)

        if not api_key or not api_key.is_active:
            raise APIKeyNotFoundError("Active API key not found")

        try:
            self.api_key_repository.deactivate(api_key)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise
