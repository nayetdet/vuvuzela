from typing import Optional
from api.utils.providers.linkedin_provider import LinkedInProvider

class ProviderInstance:
    __linkedin_provider: Optional[LinkedInProvider] = None

    @classmethod
    def get_linkedin_provider(cls):
        if cls.__linkedin_provider is None:
            cls.__linkedin_provider = LinkedInProvider()
        return cls.__linkedin_provider
