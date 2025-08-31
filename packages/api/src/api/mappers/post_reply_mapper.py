from api.schemas.response.post_reply_response_schema import PostReplyResponseSchema

class PostReplyMapper:
    @classmethod
    def to_response_schema(cls, content: str) -> PostReplyResponseSchema:
        return PostReplyResponseSchema(content=content)
