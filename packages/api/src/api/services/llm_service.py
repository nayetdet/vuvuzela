import textwrap
from typing import Optional
from xai_sdk.chat import user
from xai_sdk.sync.chat import Chat
from api.deps.llm_instance import LLMInstance
from api.models.post import Post

class LLMService:
    @classmethod
    def query(cls, post: Post) -> Optional[str]:
        user_prompt: str = textwrap.dedent(
            f"""
            # Conteúdo do Post:
            {post.content}
            
            # Conteúdo da imagem do Post:
            {post.media.content if post.media else "N/A"}
            """
        ).strip()

        chat: Chat = LLMInstance.get_chat()
        chat.append(user(user_prompt))
        return chat.sample().content
