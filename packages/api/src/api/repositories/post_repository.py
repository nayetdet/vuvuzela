from typing import List, Optional
from bson import ObjectId
from api.models.post import Post

class PostRepository:
    @classmethod
    def get_by_id(cls, post_id: str) -> Optional[Post]:
        return Post.objects.get(id__iexact=ObjectId(post_id))

    @classmethod
    def create_many(cls, posts: List[Post]) -> List[Post]:
        if posts: Post.objects.insert(posts, load_bulk=True)
        return posts

    @classmethod
    def delete_by_id(cls, post_id: str) -> int:
        return cls.get_by_id(post_id).delete()
