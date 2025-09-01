from os import getenv

class Config:
    # API
    API_LINKEDIN_RAPIDAPI_KEY: str = getenv("API_LINKEDIN_RAPIDAPI_KEY")
    API_GROQ_API_KEY: str = getenv("API_GROQ_API_KEY")
    API_GROQ_MODEL: str = getenv("API_GROQ_MODEL")

    # MongoDB
    MONGODB_DATABASE: str = getenv("MONGODB_DATABASE")
    MONGODB_HOST: str = getenv("MONGODB_HOST")
    MONGODB_USERNAME: str = getenv("MONGODB_USERNAME")
    MONGODB_PASSWORD: str = getenv("MONGODB_PASSWORD")
