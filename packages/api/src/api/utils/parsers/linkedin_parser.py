from datetime import datetime
from typing import Dict, Any, List, Optional
from api.deps.reader_instance import ReaderInstance
from api.exceptions.profile_exceptions import ProfileParsingException
from api.models.post import Post, PostMedia
from api.models.profile import Profile
from api.utils.parsers.base_parser import BaseParser

class LinkedInParser(BaseParser):
    def parse_profile(self, posts_info: List[Dict[str, Any]]) -> Profile:
        for post in posts_info:
            if post.get("post_type") != "regular":
                continue

            author: Dict[str, Any] = post.get("author", {})
            return Profile(
                username=author.get("username"),
                first_name=author.get("first_name"),
                last_name=author.get("last_name"),
                headline=author.get("headline")
            )

        raise ProfileParsingException()

    def parse_posts(self, profile: Profile, posts_info: List[Dict[str, Any]]) -> List[Post]:
        posts: List[Post] = []
        for post in posts_info:
            if post.get("post_type") != "regular":
                continue

            posts.append(Post(
                profile=profile,
                content=post.get("text"),
                url=post.get("url"),
                urn=post.get("urn"),
                full_urn=post.get("full_urn"),
                posted_at=datetime.fromtimestamp(post.get("posted_at", {}).get("timestamp", 0) / 1000),
                media=self.parse_media(post)
            ))

        return posts

    def parse_media(self, post_info: Dict[str, Any]) -> PostMedia:
        media: Dict[str, Any] = post_info.get("media", {})
        media_type: Optional[str] = media.get("type")
        media_url: Optional[str] = media.get("url")
        media_content: Optional[str] = ReaderInstance.get_image_reader().read(media_url) if media_type == "image" and media_url is not None else None
        return PostMedia(
            media_type=media_type,
            url=media_url,
            content=media_content
        )
