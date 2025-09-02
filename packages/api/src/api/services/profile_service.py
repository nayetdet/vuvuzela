from typing import List, Dict, Any, Optional
from api.deps.parser_instance import ParserInstance
from api.deps.scraper_instance import ScraperInstance
from api.exceptions.profile_exceptions import ProfileParsingException, ProfileScrapingException, ProfileNotFoundException
from api.mappers.profile_mapper import ProfileMapper
from api.models.profile import Profile
from api.repositories.post_repository import PostRepository
from api.repositories.profile_repository import ProfileRepository
from api.schemas.query.base_query_schema import PageSchema, PageableSchema
from api.schemas.query.profile_query_schema import ProfileQuerySchema
from api.schemas.request.profile_request_schema import ProfileRequestSchema
from api.schemas.response.profile_response_schema import ProfileResponseSchema
from api.utils.parsers.linkedin_parser import LinkedInParser
from api.utils.scrapers.linkedin_scraper import LinkedInScraper

class ProfileService:
    @classmethod
    def search(cls, query: ProfileQuerySchema) -> PageSchema[ProfileResponseSchema]:
        content: List[Profile] = ProfileRepository.search(query)
        total_elements: int = ProfileRepository.count()
        return PageSchema[ProfileResponseSchema](
            content=[ProfileMapper.to_response_schema(x) for x in content],
            pageable=PageableSchema(
                page_number=query.page,
                page_size=query.size,
                total_elements=total_elements
            )
        )

    @classmethod
    def get_by_username(cls, username: str) -> ProfileResponseSchema:
        profile: Optional[Profile] = ProfileRepository.get_by_username(username)
        if profile is None:
            raise ProfileNotFoundException()
        return ProfileMapper.to_response_schema(profile)

    @classmethod
    def create(cls, request: ProfileRequestSchema) -> ProfileResponseSchema:
        scraper: LinkedInScraper = ScraperInstance.get_linkedin_scraper()
        parser: LinkedInParser = ParserInstance.get_linkedin_parser()

        try: posts_info: List[Dict[str, Any]] = scraper.get_posts_info(request.username)
        except Exception:
            raise ProfileScrapingException()

        try:
            profile: Optional[Profile] = parser.parse_profile(posts_info)
            if profile is None:
                raise ProfileParsingException()
        except Exception:
            raise ProfileParsingException()

        profile = ProfileRepository.create(profile)
        PostRepository.create_many(parser.parse_posts(profile, posts_info))
        return ProfileMapper.to_response_schema(profile)

    @classmethod
    def delete_by_username(cls, username: str) -> None:
        if ProfileRepository.delete_by_username(username) == 0:
            raise ProfileNotFoundException()
