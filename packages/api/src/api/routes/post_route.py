from fastapi import APIRouter, status, Depends
from api.schemas.query.base_query_schema import PageSchema
from api.schemas.query.post_query_schema import PostQuerySchema
from api.schemas.response.post_reply_response_schema import PostReplyResponseSchema
from api.schemas.response.post_response_schema import PostResponseSchema
from api.services.post_service import PostService

router = APIRouter()

@router.get("/", response_model=PageSchema[PostResponseSchema])
def search(query: PostQuerySchema = Depends()):
    return PostService.search(query)

@router.get("/{post_id}", response_model=PostResponseSchema)
def get_by_id(post_id: str):
    return PostService.get_by_id(post_id)

@router.post("/{post_id}/replies", response_model=PostReplyResponseSchema)
def create_reply(post_id: str):
    return PostService.create_reply(post_id)

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_by_username(post_id: str):
    return PostService.delete_by_id(post_id)
