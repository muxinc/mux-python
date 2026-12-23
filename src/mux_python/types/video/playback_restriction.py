# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .user_agent_restriction_settings import UserAgentRestrictionSettings
from .referrer_domain_restriction_settings import ReferrerDomainRestrictionSettings

__all__ = ["PlaybackRestriction"]


class PlaybackRestriction(BaseModel):
    id: str
    """Unique identifier for the Playback Restriction. Max 255 characters."""

    created_at: str
    """
    Time the Playback Restriction was created, defined as a Unix timestamp (seconds
    since epoch).
    """

    referrer: ReferrerDomainRestrictionSettings
    """A list of domains allowed to play your videos."""

    updated_at: str
    """
    Time the Playback Restriction was last updated, defined as a Unix timestamp
    (seconds since epoch).
    """

    user_agent: UserAgentRestrictionSettings
    """Rules that control what user agents are allowed to play your videos.

    Please see
    [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation)
    for more details on this feature.
    """
