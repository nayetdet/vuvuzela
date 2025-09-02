from typing import Dict, Any, Optional
from api.schemas.query.base_query_schema import BaseQuerySchema

class PostQuerySchema(BaseQuerySchema):
    username: Optional[str] = None
    urn: Optional[str] = None
    full_urn: Optional[str] = None

    def get_filters(self) -> Dict[str, Any]:
        filters: Dict[str, Any] = {}
        if self.urn: filters["urn__iexact"] = self.urn
        if self.full_urn: filters["full_urn__iexact"] = self.full_urn
        return filters

    def get_profile_filters(self) -> Dict[str, Any]:
        filters: Dict[str, Any] = {}
        if self.username: filters["username__iexact"] = self.username
        return filters
