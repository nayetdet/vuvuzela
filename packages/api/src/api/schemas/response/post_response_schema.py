from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from api.schemas.response.profile_response_schema import ProfileResponseSchema

class PostMediaResponseSchema(BaseModel):
    media_type: Optional[str]
    url: Optional[str]
    content: Optional[str]

class PostResponseSchema(BaseModel):
    id: Optional[str]
    profile: Optional[ProfileResponseSchema]
    content: Optional[str]
    url: Optional[str]
    urn: Optional[str]
    full_urn: Optional[str]
    posted_at: Optional[datetime]
    media: Optional[PostMediaResponseSchema]
