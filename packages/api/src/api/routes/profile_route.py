from fastapi import APIRouter, status
from api.schemas.request.profile_request_schema import ProfileRequestSchema
from api.schemas.response.profile_response_schema import ProfileResponseSchema
from api.services.profile_service import ProfileService

router = APIRouter()

@router.get("/{username}", response_model=ProfileResponseSchema)
def get_by_username(username: str):
    return ProfileService.get_by_username(username)

@router.post("/", response_model=ProfileResponseSchema)
def create(request: ProfileRequestSchema):
    return ProfileService.create(request)

@router.delete("/{username}", status_code=status.HTTP_204_NO_CONTENT)
def delete_by_username(username: str):
    return ProfileService.delete_by_username(username)
