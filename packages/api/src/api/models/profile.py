from datetime import datetime
from typing import Optional
from mongoengine import Document, StringField, DateTimeField

class Profile(Document):
    username: str = StringField(required=True, unique=True)
    first_name: str = StringField(required=True)
    last_name: str = StringField(required=True)
    headline: Optional[str] = StringField(required=False)
    last_posted_at: Optional[datetime] = DateTimeField(required=False)
