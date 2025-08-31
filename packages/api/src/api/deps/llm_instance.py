from typing import Optional
from llama_index.llms.ollama import Ollama
from api.config import Config

class LLMInstance:
    __llm: Optional[Ollama] = None

    @classmethod
    def get_llm(cls) -> Ollama:
        if not cls.__llm:
            cls.__llm = Ollama(host=Config.OLLAMA_HOST_URL, model=Config.OLLAMA_LLM_MODEL, request_timeout=6000)
        return cls.__llm
