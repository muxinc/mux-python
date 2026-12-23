# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["LiveStreamListParams"]


class LiveStreamListParams(TypedDict, total=False):
    limit: int
    """Number of items to include in the response"""

    page: int
    """Offset by this many pages, of the size of `limit`"""

    status: Literal["active", "idle", "disabled"]
    """Filter response to return live streams with the specified status only"""

    stream_key: str
    """Filter response to return live stream for this stream key only"""
