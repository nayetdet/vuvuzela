from typing import Optional
from groq import Groq
from api.config import Config

class LLMInstance:
    __llm: Optional[Groq] = None

    @classmethod
    def get_llm(cls) -> Groq:
        if not cls.__llm:
            cls.__llm = Groq(api_key=Config.API_GROQ_API_KEY)
        return cls.__llm
