from datetime import datetime
from typing import Dict, Any, List, Optional
from abc import ABC, abstractmethod

class BaseScraper(ABC):
    @abstractmethod
    def get_posts_info(self, profile: str, start_date: Optional[datetime] = None) -> List[Dict[str, Any]]:
        pass
