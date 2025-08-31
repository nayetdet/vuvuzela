from fastapi import status
from typing import ClassVar
from api.exceptions.base_exceptions import BaseApplicationException

class ProfileNotFoundException(BaseApplicationException):
    STATUS_CODE: ClassVar[int] = status.HTTP_404_NOT_FOUND
    MESSAGE: ClassVar[str] = "O perfil solicitado não foi encontrado."

class ProfileScrapingException(BaseApplicationException):
    STATUS_CODE: ClassVar[int] = status.HTTP_502_BAD_GATEWAY
    MESSAGE: ClassVar[str] = "Ocorreu um erro ao tentar extrair dados do perfil. É provável que a chave de API tenha expirado ou esteja inválida"

class ProfileParsingException(BaseApplicationException):
    STATUS_CODE: ClassVar[int] = status.HTTP_500_INTERNAL_SERVER_ERROR
    MESSAGE: ClassVar[str] = "Erro ao processar os dados estruturados do perfil."
