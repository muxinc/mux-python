# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["UserAgentRestrictionSettings"]


class UserAgentRestrictionSettings(BaseModel):
    """Rules that control what user agents are allowed to play your videos.

    Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
    """

    allow_high_risk_user_agent: Optional[bool] = None
    """Whether or not to allow high risk user agents.

    The high risk user agents are defined by Mux.
    """

    allow_no_user_agent: Optional[bool] = None
    """Whether or not to allow views without a `User-Agent` HTTP request header."""
