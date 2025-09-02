from typing import Optional
from pydantic import BaseModel

class PostReplyResponseSchema(BaseModel):
    content: Optional[str] = None
