# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["ReferrerDomainRestrictionSettings"]


class ReferrerDomainRestrictionSettings(BaseModel):
    """A list of domains allowed to play your videos."""

    allow_no_referrer: Optional[bool] = None
    """
    A boolean to determine whether to allow or deny HTTP requests without `Referer`
    HTTP request header. Playback requests coming from non-web/native applications
    like iOS, Android or smart TVs will not have a `Referer` HTTP header. Set this
    value to `true` to allow these playback requests.
    """

    allowed_domains: Optional[List[str]] = None
    """List of domains allowed to play videos. Possible values are

    - `[]` Empty Array indicates deny video playback requests for all domains
    - `["*"]` A Single Wildcard `*` entry means allow video playback requests from
      any domain
    - `["*.example.com", "foo.com"]` A list of up to 10 domains or valid dns-style
      wildcards
    """
