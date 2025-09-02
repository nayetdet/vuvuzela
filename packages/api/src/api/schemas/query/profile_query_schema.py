from typing import Optional, Any, Dict
from api.schemas.query.base_query_schema import BaseQuerySchema

class ProfileQuerySchema(BaseQuerySchema):
    username: Optional[str] = None
    urn: Optional[str] = None
    full_urn: Optional[str] = None

    def get_filters(self) -> Dict[str, Any]:
        filters: Dict[str, Any] = {}
        if self.username: filters["username__iexact"] = self.username
        return filters
