from fastapi import APIRouter, status
from api.schemas.request.post_reply_request_schema import PostReplyRequestSchema
from api.schemas.response.post_reply_response_schema import PostReplyResponseSchema
from api.schemas.response.post_response_schema import PostResponseSchema
from api.services.post_service import PostService

router = APIRouter()

@router.get("/{post_id}", response_model=PostResponseSchema)
def get_by_id(post_id: str):
    return PostService.get_by_id(post_id)

@router.post("/{post_id}/replies", response_model=PostReplyResponseSchema)
def create_reply(post_id: str, request: PostReplyRequestSchema):
    return PostService.create_reply(post_id, request)

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_by_username(post_id: str):
    return PostService.delete_by_id(post_id)
