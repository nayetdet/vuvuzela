from typing import Optional
from api.deps.provider_instance import ProviderInstance
from api.exceptions.post_exceptions import PostNotFoundException
from api.mappers.post_mapper import PostMapper
from api.mappers.post_reply_mapper import PostReplyMapper
from api.models.post import Post
from api.repositories.post_repository import PostRepository
from api.schemas.request.post_reply_request_schema import PostReplyRequestSchema
from api.schemas.response.post_reply_response_schema import PostReplyResponseSchema
from api.schemas.response.post_response_schema import PostResponseSchema
from api.services.llm_service import LLMService

class PostService:
    @classmethod
    def get_by_id(cls, post_id: str) -> PostResponseSchema:
        post: Optional[Post] = PostRepository.get_by_id(post_id)
        if post is None:
            raise PostNotFoundException()
        return PostMapper.to_response_schema(post)

    @classmethod
    def create_reply(cls, post_id: str, request: PostReplyRequestSchema) -> PostReplyResponseSchema:
        post: Optional[Post] = PostRepository.get_by_id(post_id)
        if post is None:
            raise PostNotFoundException()

        content: str = LLMService.query(post)
        ProviderInstance.get_linkedin_provider().create_reply(request.li_at, request.jessionid, post.full_urn, content)
        return PostReplyMapper.to_response_schema(content)

    @classmethod
    def delete_by_id(cls, post_id: str) -> None:
        if PostRepository.delete_by_id(post_id) == 0:
            raise PostNotFoundException()
