from pydantic import BaseModel

class PostReplyRequestSchema(BaseModel):
    li_at: str
    jessionid: str
