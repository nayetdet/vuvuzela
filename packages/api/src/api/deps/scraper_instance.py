from typing import Optional
from api.config import Config
from api.utils.scrapers.linkedin_scraper import LinkedInScraper

class ScraperInstance:
    __linkedin_scraper: Optional[LinkedInScraper] = None

    @classmethod
    def get_linkedin_scraper(cls) -> LinkedInScraper:
        if cls.__linkedin_scraper is None:
            cls.__linkedin_scraper = LinkedInScraper(Config.API_RAPIDAPI_LINKEDIN_API_KEY)
        return cls.__linkedin_scraper
