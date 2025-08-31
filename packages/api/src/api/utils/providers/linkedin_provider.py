import requests
from typing import Any, Dict
from api.utils.providers.base_provider import BaseProvider

class LinkedInProvider(BaseProvider):
    def __init__(self) -> None:
        self.__session: requests.Session = requests.Session()
        self.__session.headers.update({
            "accept": "application/vnd.linkedin.normalized+json+2.1",
            "accept-language": "en-US,en;q=0.9",
            "content-type": "application/json; charset=UTF-8",
            "user-agent": "Mozilla/5.0",
            "x-restli-protocol-version": "2.0.0"
        })

    def create_reply(self, li_at: str, jessionid: str, full_urn: str, content: str) -> None:
        url: str = "https://www.linkedin.com/voyager/api/voyagerSocialDashNormComments?decorationId=com.linkedin.voyager.dash.deco.social.NormComment-43"
        params: Dict[str, Any] = {
            "commentary": {
                "$type": "com.linkedin.voyager.dash.common.text.TextViewModel",
                "attributesV2": [],
                "text": content
            },
            "threadUrn": full_urn
        }

        self.__session.cookies["li_at"] = li_at
        self.__session.cookies["JSESSIONID"] = jessionid
        self.__session.headers["csrf-token"] = jessionid

        response = self.__session.post(url, json=params)
        response.raise_for_status()
