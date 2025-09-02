from os import getenv

class Config:
    # API
    API_RAPIDAPI_LINKEDIN_API_KEY: str = getenv("API_RAPIDAPI_LINKEDIN_API_KEY")
    API_LINKEDIN_EMAIL: str = getenv("API_LINKEDIN_EMAIL")
    API_LINKEDIN_PASSWORD: str = getenv("API_LINKEDIN_PASSWORD")
    API_GROQ_API_KEY: str = getenv("API_GROQ_API_KEY")
    API_GROQ_MODEL: str = getenv("API_GROQ_MODEL")

    # MongoDB
    MONGODB_DATABASE: str = getenv("MONGODB_DATABASE")
    MONGODB_HOST: str = getenv("MONGODB_HOST")
    MONGODB_USERNAME: str = getenv("MONGODB_USERNAME")
    MONGODB_PASSWORD: str = getenv("MONGODB_PASSWORD")

    # Selenium
    SELENIUM_WEBDRIVER_HOST: str = getenv("SELENIUM_WEBDRIVER_HOST")
