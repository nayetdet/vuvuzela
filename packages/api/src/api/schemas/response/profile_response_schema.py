from typing import Optional
from pydantic import BaseModel

class ProfileResponseSchema(BaseModel):
    id: Optional[str] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    headline: Optional[str] = None
