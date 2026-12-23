# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr

__all__ = ["VideoViewListParams"]


class VideoViewListParams(TypedDict, total=False):
    error_id: int
    """
    Filter video views by the provided error ID (as returned in the error_type_id
    field in the list video views endpoint). If you provide any as the error ID,
    this will filter the results to those with any error.
    """

    filters: SequenceNotStr[str]
    """Filter results using key:value pairs.

    Must be provided as an array query string parameter.

    **Basic filtering:**

    - `filters[]=dimension:value` - Include rows where dimension equals value
    - `filters[]=!dimension:value` - Exclude rows where dimension equals value

    **For trace dimensions (like video_cdn_trace):**

    - `filters[]=+dimension:value` - Include rows where trace contains value
    - `filters[]=-dimension:value` - Exclude rows where trace contains value
    - `filters[]=dimension:[value1,value2]` - Exact trace match

    **Examples:**

    - `filters[]=country:US` - US views only
    - `filters[]=+video_cdn_trace:fastly` - Views using Fastly CDN
    """

    limit: int
    """Number of items to include in the response"""

    metric_filters: SequenceNotStr[str]
    """
    Limit the results to rows that match inequality conditions from provided metric
    comparison clauses. Must be provided as an array query string parameter.

    Possible filterable metrics are the same as the set of metric ids, with the
    exceptions of `exits_before_video_start`, `unique_viewers`,
    `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

    Example:

    - `metric_filters[]=aggregate_startup_time>=1000`
    """

    order_direction: Literal["asc", "desc"]
    """Sort order."""

    page: int
    """Offset by this many pages, of the size of `limit`"""

    timeframe: SequenceNotStr[str]
    """Timeframe window to limit results by.

    Must be provided as an array query string parameter (e.g. timeframe[]=).

    Accepted formats are...

    - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
    - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`
    """

    viewer_id: str
    """Viewer ID to filter results by.

    This value may be provided by the integration, or may be created by Mux.
    """
