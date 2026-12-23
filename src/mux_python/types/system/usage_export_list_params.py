# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from ..._types import SequenceNotStr

__all__ = ["UsageExportListParams"]


class UsageExportListParams(TypedDict, total=False):
    download_url_ttl: int
    """Lifetime in seconds for the pre-signed download URL."""

    limit: int
    """Number of items to include in the response"""

    page: int
    """Offset by this many pages, of the size of `limit`"""

    timeframe: SequenceNotStr[str]
    """Timeframe window to limit results by.

    Must be provided as an array query string parameter (e.g. timeframe[]=).

    Accepted formats are...

    - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
    - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`
    """
