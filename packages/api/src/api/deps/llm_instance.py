import textwrap
from typing import Optional
from xai_sdk import Client
from xai_sdk.chat import system
from xai_sdk.sync.chat import Chat
from api.config import Config

class LLMInstance:
    __llm_client: Optional[Client] = None
    __llm_chat: Optional[Chat] = None
    __llm_system_prompt: str = textwrap.dedent(
        """
        Você é um profissional do LinkedIn interagindo com conteúdo relevante da sua rede.  
        Seu objetivo é escrever um comentário autêntico e engajador para o post abaixo.
        
        # Instruções:
        - Crie um comentário autêntico, como se fosse um humano real vendo o post
        - Seja natural, cordial e profissional
        - Comente sobre aspectos específicos do conteúdo, não genéricos
        - Mencione elementos relevantes das imagens se aplicável
        - Mostre engajamento genuíno (concordância, pergunta relevante, compartilhamento de experiência)
        - Mantenha entre 2-4 frases
        - Use tom caloroso mas profissional
        - Evite emojis excessivos (máximo 1 se muito apropriado)
        - Não seja muito formal ou robótico
        """
    ).strip()

    @classmethod
    def get_client(cls) -> Client:
        if not cls.__llm_client:
            cls.__llm_client = Client(api_key=Config.API_XAI_API_KEY)
        return cls.__llm_client

    @classmethod
    def get_chat(cls) -> Chat:
        if not cls.__llm_chat:
            cls.__llm_chat = cls.get_client().chat.create(
                model=Config.API_XAI_MODEL,
                messages=[system(cls.__llm_system_prompt)],
                temperature=0
            )
        return cls.__llm_chat
