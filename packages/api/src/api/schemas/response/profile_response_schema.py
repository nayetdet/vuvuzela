from typing import Optional
from pydantic import BaseModel

class ProfileResponseSchema(BaseModel):
    id: Optional[str]
    username: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    headline: Optional[str]
