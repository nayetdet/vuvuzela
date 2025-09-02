from typing import List, Optional, Any, Dict
from bson import ObjectId
from api.models.post import Post
from api.models.profile import Profile
from api.schemas.query.post_query_schema import PostQuerySchema

class PostRepository:
    @classmethod
    def search(cls, query: PostQuerySchema) -> List[Post]:
        filters: Dict[str, Any] = query.get_filters()
        if profile_filters := query.get_profile_filters():
            profile_ids: List[ObjectId] = list(Profile.objects.filter(**profile_filters).only("id").scalar("id"))
            if not profile_ids:
                return []

            filters["profile__in"] = profile_ids
        return list(Post.objects.filter(**filters).order_by(query.get_order_by()).skip(query.get_skip()).limit(query.size))

    @classmethod
    def get_by_id(cls, post_id: str) -> Optional[Post]:
        return Post.objects(id__iexact=ObjectId(post_id)).first()

    @classmethod
    def create_many(cls, posts: List[Post]) -> List[Post]:
        if posts: Post.objects.insert(posts, load_bulk=True)
        return posts

    @classmethod
    def delete_by_id(cls, post_id: str) -> int:
        return cls.get_by_id(post_id).delete()

    @classmethod
    def count(cls) -> int:
        return Post.objects.count()
