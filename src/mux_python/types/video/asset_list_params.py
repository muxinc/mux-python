# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AssetListParams"]


class AssetListParams(TypedDict, total=False):
    cursor: str
    """This parameter is used to request pages beyond the first.

    You can find the cursor value in the `next_cursor` field of paginated responses.
    """

    limit: int
    """Number of items to include in the response"""

    live_stream_id: str
    """Filter response to return all the assets for this live stream only"""

    page: int
    """Offset by this many pages, of the size of `limit`"""

    upload_id: str
    """Filter response to return an asset created from this direct upload only"""
