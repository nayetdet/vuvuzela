from fastapi import FastAPI
from api.database import init_mongodb
from api.exceptions import register_exception_handlers
from api.middlewares import register_middlewares
from api.routes import register_routes
from api.schedulers import lifespan

init_mongodb()

app = FastAPI(title="Vuvuzela: API", lifespan=lifespan)

register_middlewares(app)
register_exception_handlers(app)
register_routes(app)
