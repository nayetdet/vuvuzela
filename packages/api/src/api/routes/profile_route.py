from fastapi import APIRouter, status, Depends
from api.schemas.query.base_query_schema import PageSchema
from api.schemas.query.profile_query_schema import ProfileQuerySchema
from api.schemas.request.profile_request_schema import ProfileRequestSchema
from api.schemas.response.profile_response_schema import ProfileResponseSchema
from api.services.profile_service import ProfileService

router = APIRouter()

@router.get("/", response_model=PageSchema[ProfileResponseSchema])
def search(query: ProfileQuerySchema = Depends()):
    return ProfileService.search(query)

@router.get("/{username}", response_model=ProfileResponseSchema)
def get_by_username(username: str):
    return ProfileService.get_by_username(username)

@router.post("/", response_model=ProfileResponseSchema)
def create(request: ProfileRequestSchema):
    return ProfileService.create(request)

@router.delete("/{username}", status_code=status.HTTP_204_NO_CONTENT)
def delete_by_username(username: str):
    return ProfileService.delete_by_username(username)
