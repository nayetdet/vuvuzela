import re
import textwrap
from api.deps.llm_instance import LLMInstance
from api.models.post import Post

class LLMService:
    @classmethod
    def query(cls, post: Post) -> str:
        prompt: str = textwrap.dedent(
            f"""
            Você é um profissional do LinkedIn interagindo com conteúdo relevante da sua rede.  
            Seu objetivo é escrever um comentário autêntico e engajador para o post abaixo.
            
            ### CONTEÚDO DO POST:
            {post.content}
            
            ### CONTEÚDO DA IMAGEM DO POST:
            {post.media.content if post.media else "N/A"}
            
            ### INSTRUÇÕES:
            - Crie um comentário autêntico, como se fosse um humano real vendo o post
            - Seja natural, cordial e profissional
            - Comente sobre aspectos específicos do conteúdo, não genéricos
            - Mencione elementos relevantes das imagens se aplicável
            - Mostre engajamento genuíno (concordância, pergunta relevante, compartilhamento de experiência)
            - Mantenha entre 2-4 frases
            - Use tom caloroso mas profissional
            - Evite emojis excessivos (máximo 1 se muito apropriado)
            - Não seja muito formal ou robótico

            ### COMENTÁRIO FINAL:
            """
        ).strip()

        return cls.__sanitize_text(LLMInstance.get_llm().complete(prompt).text)

    @classmethod
    def __sanitize_text(cls, content: str) -> str:
        return re.sub(r"[^\x20-\x7EÀ-ÿ]+", "", " ".join(content.split()))
