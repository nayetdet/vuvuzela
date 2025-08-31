from api.models.profile import Profile
from api.schemas.response.profile_response_schema import ProfileResponseSchema

class ProfileMapper:
    @classmethod
    def to_response_schema(cls, profile: Profile) -> ProfileResponseSchema:
        return ProfileResponseSchema(
            id=str(profile.id),
            username=profile.username,
            first_name=profile.first_name,
            last_name=profile.last_name,
            headline=profile.headline
        )
