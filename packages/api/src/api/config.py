from os import getenv

class Config:
    # API
    API_LINKEDIN_RAPIDAPI_KEY: str = getenv("API_LINKEDIN_RAPIDAPI_KEY")

    # MongoDB
    MONGODB_DATABASE: str = getenv("MONGODB_DATABASE")
    MONGODB_HOST: str = getenv("MONGODB_HOST")
    MONGODB_USERNAME: str = getenv("MONGODB_USERNAME")
    MONGODB_PASSWORD: str = getenv("MONGODB_PASSWORD")

    # Ollama
    OLLAMA_HOST_URL: str = getenv("OLLAMA_HOST_URL")
    OLLAMA_LLM_MODEL: str = getenv("OLLAMA_LLM_MODEL")
