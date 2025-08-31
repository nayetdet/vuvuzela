from mongoengine import connect
from api.config import Config

def init_mongodb() -> None:
    connect(
        db=Config.MONGODB_DATABASE,
        host=Config.MONGODB_HOST,
        username=Config.MONGODB_USERNAME,
        password=Config.MONGODB_PASSWORD,
        port=27017
    )
