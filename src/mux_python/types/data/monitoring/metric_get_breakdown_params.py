# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ...._types import SequenceNotStr

__all__ = ["MetricGetBreakdownParams"]


class MetricGetBreakdownParams(TypedDict, total=False):
    dimension: Literal[
        "asn",
        "cdn",
        "country",
        "operating_system",
        "player_name",
        "region",
        "stream_type",
        "sub_property_id",
        "video_series",
        "video_title",
        "view_has_ad",
    ]
    """Dimension the specified value belongs to"""

    filters: SequenceNotStr[str]
    """Limit the results to rows that match conditions from provided key:value pairs.

    Must be provided as an array query string parameter.

    To exclude rows that match a certain condition, prepend a `!` character to the
    dimension.

    Possible filter names are the same as returned by the List Monitoring Dimensions
    endpoint.

    Example:

    - `filters[]=operating_system:windows&filters[]=!country:US`
    """

    order_by: Literal["negative_impact", "value", "views", "field"]
    """Value to order the results by"""

    order_direction: Literal["asc", "desc"]
    """Sort order."""

    timestamp: int
    """Timestamp to limit results by.

    This value must be provided as a unix timestamp. Defaults to the current unix
    timestamp.
    """
