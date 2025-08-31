from api.mappers.profile_mapper import ProfileMapper
from api.models.post import Post, PostMedia
from api.schemas.response.post_response_schema import PostResponseSchema, PostMediaResponseSchema

class PostMediaMapper:
    @classmethod
    def to_response_schema(cls, media: PostMedia) -> PostMediaResponseSchema:
        return PostMediaResponseSchema(
            media_type=media.media_type,
            url=media.url,
            content=media.content
        )

class PostMapper:
    @classmethod
    def to_response_schema(cls, post: Post) -> PostResponseSchema:
        return PostResponseSchema(
            id=str(post.id),
            profile=ProfileMapper.to_response_schema(post.profile),
            content=post.content,
            url=post.url,
            urn=post.urn,
            full_urn=post.full_urn,
            posted_at=post.posted_at,
            media=PostMediaMapper.to_response_schema(post.media)
        )
