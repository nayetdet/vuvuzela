from pydantic import BaseModel

class ProfileRequestSchema(BaseModel):
    username: str
