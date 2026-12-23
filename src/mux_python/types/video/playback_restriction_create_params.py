# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["PlaybackRestrictionCreateParams", "Referrer", "UserAgent"]


class PlaybackRestrictionCreateParams(TypedDict, total=False):
    referrer: Required[Referrer]
    """A list of domains allowed to play your videos."""

    user_agent: Required[UserAgent]
    """Rules that control what user agents are allowed to play your videos.

    Please see
    [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation)
    for more details on this feature.
    """


class Referrer(TypedDict, total=False):
    """A list of domains allowed to play your videos."""

    allowed_domains: Required[SequenceNotStr[str]]
    """List of domains allowed to play videos. Possible values are

    - `[]` Empty Array indicates deny video playback requests for all domains
    - `["*"]` A Single Wildcard `*` entry means allow video playback requests from
      any domain
    - `["*.example.com", "foo.com"]` A list of up to 10 domains or valid dns-style
      wildcards
    """

    allow_no_referrer: bool
    """
    A boolean to determine whether to allow or deny HTTP requests without `Referer`
    HTTP request header. Playback requests coming from non-web/native applications
    like iOS, Android or smart TVs will not have a `Referer` HTTP header. Set this
    value to `true` to allow these playback requests.
    """


class UserAgent(TypedDict, total=False):
    """Rules that control what user agents are allowed to play your videos.

    Please see [Using User-Agent HTTP header for validation](https://docs.mux.com/guides/secure-video-playback#using-user-agent-http-header-for-validation) for more details on this feature.
    """

    allow_high_risk_user_agent: bool
    """Whether or not to allow high risk user agents.

    The high risk user agents are defined by Mux.
    """

    allow_no_user_agent: bool
    """Whether or not to allow views without a `User-Agent` HTTP request header."""
