from fastapi import APIRouter, FastAPI
from api.routes import post_route, profile_route

def register_routes(app: FastAPI) -> None:
    router = APIRouter(prefix="/v1")
    router.include_router(post_route.router, prefix="/posts", tags=["Post"])
    router.include_router(profile_route.router, prefix="/profiles", tags=["Profile"])
    app.include_router(router)
