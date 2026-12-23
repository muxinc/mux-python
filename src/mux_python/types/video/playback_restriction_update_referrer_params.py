# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["PlaybackRestrictionUpdateReferrerParams"]


class PlaybackRestrictionUpdateReferrerParams(TypedDict, total=False):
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
