from typing import List, Optional
from api.models.post import Post
from api.models.profile import Profile
from api.schemas.query.profile_query_schema import ProfileQuerySchema

class ProfileRepository:
    @staticmethod
    def search(query: ProfileQuerySchema) -> List[Profile]:
        return list(Profile.objects.filter(**query.get_filters()).order_by(query.get_order_by()).skip(query.get_skip()).limit(query.size))

    @classmethod
    def get_all(cls) -> List[Profile]:
        return list(Profile.objects)

    @classmethod
    def get_by_username(cls, username: str) -> Optional[Profile]:
        return Profile.objects(username__iexact=username).first()

    @classmethod
    def create(cls, profile: Profile) -> Profile:
        profile.save()
        return profile

    @classmethod
    def update_last_posted_at(cls, profile: Profile) -> Profile:
        last_post: Optional[Post] = Post.objects(profile=profile).order_by("-posted_at").first()
        if last_post is not None:
            profile.last_posted_at = last_post.posted_at
            profile.save()
        return profile

    @classmethod
    def delete_by_username(cls, username: str) -> int:
        return cls.get_by_username(username).delete()

    @classmethod
    def count(cls) -> int:
        return Profile.objects.count()
