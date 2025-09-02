from typing import Optional, List
from api.deps.provider_instance import ProviderInstance
from api.exceptions.post_exceptions import PostNotFoundException
from api.mappers.post_mapper import PostMapper
from api.mappers.post_reply_mapper import PostReplyMapper
from api.models.post import Post
from api.repositories.post_repository import PostRepository
from api.schemas.query.base_query_schema import PageSchema, PageableSchema
from api.schemas.query.post_query_schema import PostQuerySchema
from api.schemas.response.post_reply_response_schema import PostReplyResponseSchema
from api.schemas.response.post_response_schema import PostResponseSchema
from api.services.llm_service import LLMService

class PostService:
    @classmethod
    def search(cls, query: PostQuerySchema) -> PageSchema[PostResponseSchema]:
        content: List[Post] = PostRepository.search(query)
        total_elements: int = PostRepository.count()
        return PageSchema[PostResponseSchema](
            content=[PostMapper.to_response_schema(x) for x in content],
            pageable=PageableSchema(
                page_number=query.page,
                page_size=query.size,
                total_elements=total_elements
            )
        )

    @classmethod
    def get_by_id(cls, post_id: str) -> PostResponseSchema:
        post: Optional[Post] = PostRepository.get_by_id(post_id)
        if post is None:
            raise PostNotFoundException()
        return PostMapper.to_response_schema(post)

    @classmethod
    def create_reply(cls, post_id: str) -> PostReplyResponseSchema:
        post: Optional[Post] = PostRepository.get_by_id(post_id)
        if post is None:
            raise PostNotFoundException()

        content: str = LLMService.query(post)
        ProviderInstance.get_linkedin_provider().create_reply(post.full_urn, content)
        return PostReplyMapper.to_response_schema(content)

    @classmethod
    def delete_by_id(cls, post_id: str) -> None:
        if PostRepository.delete_by_id(post_id) == 0:
            raise PostNotFoundException()
