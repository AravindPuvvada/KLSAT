
from typing import Literal

from pydantic import BaseModel


# JWT authentication response
class TokenResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
