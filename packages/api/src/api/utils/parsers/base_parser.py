from typing import Dict, Any, List
from abc import ABC, abstractmethod
from api.models.post import Post, PostMedia
from api.models.profile import Profile

class BaseParser(ABC):
    @abstractmethod
    def parse_profile(self, posts_info: List[Dict[str, Any]]) -> Profile:
        pass

    @abstractmethod
    def parse_posts(self, profile: Profile, posts_info: List[Dict[str, Any]]) -> List[Post]:
        pass

    @abstractmethod
    def parse_media(self, post_info: Dict[str, Any]) -> PostMedia:
        pass
