from pydantic import BaseModel
from typing import Optional


class UserSchema(BaseModel):
    email: str
    username: Optional[str]
    password: str