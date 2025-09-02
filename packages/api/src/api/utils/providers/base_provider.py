from abc import ABC, abstractmethod

class BaseProvider(ABC):
    @abstractmethod
    def create_reply(self, full_urn: str, content: str) -> None:
        pass
