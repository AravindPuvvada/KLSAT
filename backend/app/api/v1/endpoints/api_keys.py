
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.api_key import APIKeyGenerated

from app.services.api_key_service import (
    APIKeyService,
    ProjectNotFoundError,
    APIKeyNotFoundError,
    NoFieldsSelectedError
)

from app.api.dependencies import get_current_user


router = APIRouter(prefix="/projects", tags=["Project API Keys"])


# Generate or regenerate a project's API key
@router.post(
    "/{project_id}/api-key",
    response_model=APIKeyGenerated,
    status_code=status.HTTP_201_CREATED
)
def generate_api_key(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return APIKeyService(db).generate_key(
            project_id=project_id,
            user_id=current_user.user_id
        )

    except ProjectNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc

    except NoFieldsSelectedError as exc:
        raise HTTPException(409, str(exc)) from exc


# Revoke a project's API key
@router.delete(
    "/{project_id}/api-key",
    status_code=status.HTTP_204_NO_CONTENT
)
def revoke_api_key(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        APIKeyService(db).revoke_key(
            project_id=project_id,
            user_id=current_user.user_id
        )

    except ProjectNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc

    except APIKeyNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
