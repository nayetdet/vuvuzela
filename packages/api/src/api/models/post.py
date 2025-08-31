from datetime import datetime
from typing import Optional, List
from mongoengine import (
    Document,
    EmbeddedDocument,
    ReferenceField,
    StringField,
    DateTimeField,
    EmbeddedDocumentField,
    CASCADE
)

from api.models.profile import Profile

class PostMedia(EmbeddedDocument):
    media_type: str = StringField(required=True)
    url: str = StringField(required=True)
    content: Optional[str] = StringField(required=False)

class Post(Document):
    profile: Profile = ReferenceField(Profile, required=True, reverse_delete_rule=CASCADE)
    content: str = StringField(required=True)
    url: str = StringField(required=True)
    urn: str = StringField(required=True)
    full_urn: str = StringField(required=True)
    posted_at: datetime = DateTimeField(required=True)
    media: Optional[PostMedia] = EmbeddedDocumentField(PostMedia, required=False)
