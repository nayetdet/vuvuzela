from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from api.schemas.response.profile_response_schema import ProfileResponseSchema

class PostMediaResponseSchema(BaseModel):
    media_type: Optional[str] = None
    url: Optional[str] = None
    content: Optional[str] = None

class PostResponseSchema(BaseModel):
    id: Optional[str] = None
    profile: Optional[ProfileResponseSchema] = None
    content: Optional[str] = None
    url: Optional[str] = None
    urn: Optional[str] = None
    full_urn: Optional[str] = None
    posted_at: Optional[datetime] = None
    media: Optional[PostMediaResponseSchema] = None
