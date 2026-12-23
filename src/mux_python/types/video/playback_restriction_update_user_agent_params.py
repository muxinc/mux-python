# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["PlaybackRestrictionUpdateUserAgentParams"]


class PlaybackRestrictionUpdateUserAgentParams(TypedDict, total=False):
    allow_high_risk_user_agent: Required[bool]
    """Whether or not to allow high risk user agents.

    The high risk user agents are defined by Mux.
    """

    allow_no_user_agent: Required[bool]
    """Whether or not to allow views without a `User-Agent` HTTP request header."""
