# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["SubviewMetricListComparisonValuesParams"]


class SubviewMetricListComparisonValuesParams(TypedDict, total=False):
    dimension: Required[str]
    """Name of the dimension to compare across.

    See the List Subview Dimensions endpoint for the valid values for a given
    subview type.
    """

    values: Required[SequenceNotStr[str]]
    """The dimension values to compare, up to 4.

    Must be provided as an array query string parameter. Use `__empty__` to select
    subviews where the dimension has no value.

    Example: `values[]=US&values[]=FR`
    """

    breakdown_value_limit: int
    """Number of breakdown rows to include per selected dimension value."""

    filters: SequenceNotStr[str]
    """Filter results using key:value pairs.

    Must be provided as an array query string parameter.

    The set of filterable dimensions is distinct from the main Data API's
    dimensions, and depends on the subview type — see the List Subview Dimensions
    endpoint for the valid names.

    - `filters[]=dimension:value` - Include rows where dimension equals value
    - `filters[]=!dimension:value` - Exclude rows where dimension equals value
    - `filters[]=dimension:__empty__` - Include rows where the dimension has no
      value

    Example: `filters[]=country:US`
    """

    group_by: List[
        Literal[
            "video_source_bitrate",
            "video_source_width",
            "video_source_height",
            "video_source_fps",
            "video_source_codec",
            "video_source_rendition_name",
        ]
    ]
    """Subview attributes to group the results by.

    Must be provided as an array query string parameter. Currently only supported
    for the `rendition` subview type, as any combination of the 6 enum values below.

    If omitted, defaults to grouping by every attribute available for the subview
    type.
    """

    timeframe: SequenceNotStr[str]
    """Timeframe window to limit results by.

    Must be provided as an array query string parameter (e.g. timeframe[]=).

    Accepted formats are...

    - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
    - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`
    """
