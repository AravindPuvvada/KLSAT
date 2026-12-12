
from datetime import datetime

from pydantic import BaseModel, ConfigDict


# Response when a new API key is generated
class APIKeyGenerated(BaseModel):
    project_id: int
    api_key: str
    created_at: datetime


# Safe API key information for future requests
class APIKeyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    project_id: int
    created_at: datetime
    is_active: bool
