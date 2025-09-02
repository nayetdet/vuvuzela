import re
import textwrap
from typing import Optional
from groq.types.chat import ChatCompletionSystemMessageParam, ChatCompletionUserMessageParam
from api.config import Config
from api.deps.llm_instance import LLMInstance
from api.models.post import Post

class LLMService:
    @classmethod
    def query(cls, post: Post) -> Optional[str]:
        chat = LLMInstance.get_llm().chat.completions.create(
            model=Config.API_GROQ_MODEL,
            messages=[
                ChatCompletionSystemMessageParam(
                    role="system",
                    content=textwrap.dedent(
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
                ),
                ChatCompletionUserMessageParam(
                    role="user",
                    content=textwrap.dedent(
                        f"""
                        # Conteúdo do Post:
                        {post.content}

                        # Conteúdo da imagem do Post:
                        {post.media.content if post.media else "N/A"}
                        """
                    ).strip()
                )
            ]
        )

        return cls.__sanitize_content(chat.choices[0].message.content)

    @classmethod
    def __sanitize_content(cls, content: str) -> str:
        return re.sub(r"[^\x20-\x7EÀ-ÿ]+", "", " ".join(content.split())).strip("'").strip('"')
