
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User

from app.schemas.field import (
    ProjectFieldCreate,
    ProjectFieldResponse,
    ProjectSettingsUpdate
)

from app.services.field_service import (
    ProjectFieldService,
    ProjectNotFoundError,
    FieldNotFoundError,
    FieldLimitExceededError,
    DuplicateFieldNameError
)

from app.api.dependencies import get_current_user


router = APIRouter(prefix="/projects", tags=["Project Fields"])


@router.post(
    "/{project_id}/fields",
    response_model=ProjectFieldResponse,
    status_code=status.HTTP_201_CREATED
)
def create_field(
    project_id: int,
    payload: ProjectFieldCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return ProjectFieldService(db).create_field(
            project_id=project_id,
            user_id=current_user.user_id,
            field_name=payload.field_name
        )

    except ProjectNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    except FieldLimitExceededError as exc:
        raise HTTPException(409, str(exc)) from exc
    except DuplicateFieldNameError as exc:
        raise HTTPException(409, str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@router.get(
    "/{project_id}/fields",
    response_model=list[ProjectFieldResponse]
)
def get_fields(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return ProjectFieldService(db).get_project_fields(
            project_id=project_id,
            user_id=current_user.user_id
        )

    except ProjectNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc


@router.delete(
    "/{project_id}/fields/{field_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_field(
    project_id: int,
    field_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        ProjectFieldService(db).delete_field(
            field_id=field_id,
            project_id=project_id,
            user_id=current_user.user_id
        )

    except ProjectNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    except FieldNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc


@router.put(
    "/{project_id}/settings",
    response_model=list[ProjectFieldResponse]
)
def update_project_settings(
    project_id: int,
    payload: ProjectSettingsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return ProjectFieldService(db).update_selected_fields(
            project_id=project_id,
            user_id=current_user.user_id,
            selected_fields=payload.selected_fields
        )

    except ProjectNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    except FieldNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    except FieldLimitExceededError as exc:
        raise HTTPException(409, str(exc)) from exc
    except DuplicateFieldNameError as exc:
        raise HTTPException(409, str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
