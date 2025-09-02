from typing import List, Dict, Any
from api.deps.parser_instance import ParserInstance
from api.deps.provider_instance import ProviderInstance
from api.deps.scraper_instance import ScraperInstance
from api.exceptions.profile_exceptions import ProfileScrapingException, ProfileParsingException
from api.models.post import Post
from api.models.profile import Profile
from api.repositories.post_repository import PostRepository
from api.repositories.profile_repository import ProfileRepository
from api.services.llm_service import LLMService

class ProfileScheduler:
    @classmethod
    def run(cls) -> None:
        profiles: List[Profile] = ProfileRepository.get_all()
        for profile in profiles:
            if profile.last_posted_at is None:
                profile = ProfileRepository.update_last_posted_at(profile)

            try: posts_info: List[Dict[str, Any]] = ScraperInstance.get_linkedin_scraper().get_posts_info(profile.username, profile.last_posted_at)
            except Exception:
                raise ProfileScrapingException()

            try: posts: List[Post] = ParserInstance.get_linkedin_parser().parse_posts(profile, posts_info)
            except Exception:
                raise ProfileParsingException()

            posts: List[Post] = PostRepository.create_many(posts)
            if posts:
                ProfileRepository.update_last_posted_at(profile)

            for post in posts:
                content: str = LLMService.query(post)
                ProviderInstance.get_linkedin_provider().create_reply(post.full_urn, content)
