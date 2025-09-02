import requests
from datetime import datetime
from typing import Dict, Any, List, Optional
from api.utils.scrapers.base_scraper import BaseScraper

class LinkedInScraper(BaseScraper):
    """
    API: https://rapidapi.com/karimgreek/api/linkedin-scraper-api-real-time-fast-affordable
    Observação: Certifique-se de que a chave da API esteja válida e ativa para evitar falhas nas requisições.
    """

    API_HOST: str = "linkedin-scraper-api-real-time-fast-affordable.p.rapidapi.com"

    def __init__(self, api_key: str) -> None:
        self.__session: requests.Session = requests.Session()
        self.__headers: Dict[str, Any] = {
            "x-rapidapi-host": self.API_HOST,
            "x-rapidapi-key": api_key,
        }

    def get_posts_info(self, profile: str, start_date: Optional[datetime] = None) -> List[Dict[str, Any]]:
        url: str = f"https://{self.API_HOST}/profile/posts"
        params: Dict[str, Any] = {
            "username": profile
        }

        response = self.__session.get(url, params=params, headers=self.__headers)
        response.raise_for_status()

        posts_info: List[Dict[str, Any]] = response.json().get("data", {}).get("posts", [])
        if start_date is not None:
            start_timestamp: int = int(start_date.timestamp() * 1000)
            posts_info = [post for post in posts_info if post.get("posted_at", {}).get("timestamp", 0) > start_timestamp]
        return posts_info
