# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr

__all__ = ["PlaybackIdsHotspotsParams"]


class PlaybackIdsHotspotsParams(TypedDict, total=False):
    limit: int
    """Maximum number of hotspots to return. If omitted, all hotspots are returned."""

    order_direction: Literal["asc", "desc"]
    """Sort order."""

    timeframe: SequenceNotStr[str]
    """Timeframe window to limit results by.

    Must be provided as an array query string parameter (e.g. timeframe[]=).

    Accepted formats are...

    - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
    - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`
    """
