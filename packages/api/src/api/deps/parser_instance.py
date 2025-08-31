from typing import Optional
from api.utils.parsers.linkedin_parser import LinkedInParser

class ParserInstance:
    __linkedin_parser: Optional[LinkedInParser] = None

    @classmethod
    def get_linkedin_parser(cls) -> LinkedInParser:
        if cls.__linkedin_parser is None:
            cls.__linkedin_parser = LinkedInParser()
        return cls.__linkedin_parser
