from abc import ABC, abstractmethod

class BaseProvider(ABC):
    @abstractmethod
    def create_reply(self, li_at: str, jessionid: str, full_urn: str, content: str) -> None:
        pass
