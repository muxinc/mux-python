# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from ..._types import SequenceNotStr

__all__ = ["DeliveryUsageListParams"]


class DeliveryUsageListParams(TypedDict, total=False):
    asset_id: str
    """Filter response to return delivery usage for this asset only.

    You cannot specify both the `asset_id` and `live_stream_id` parameters together.
    """

    limit: int
    """Number of items to include in the response"""

    live_stream_id: str
    """Filter response to return delivery usage for assets for this live stream.

    You cannot specify both the `asset_id` and `live_stream_id` parameters together.
    """

    page: int
    """Offset by this many pages, of the size of `limit`"""

    timeframe: SequenceNotStr[str]
    """Time window to get delivery usage information.

    timeframe[0] indicates the start time, timeframe[1] indicates the end time in
    seconds since the Unix epoch. Default time window is 1 hour representing usage
    from 13th to 12th hour from when the request is made.
    """
