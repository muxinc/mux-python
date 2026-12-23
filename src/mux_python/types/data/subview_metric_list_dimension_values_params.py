# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr

__all__ = ["SubviewMetricListDimensionValuesParams"]


class SubviewMetricListDimensionValuesParams(TypedDict, total=False):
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

    limit: int
    """Number of items to include in the response."""

    order_by: Literal["playing_time", "value"]
    """Value to order the results by."""

    order_direction: Literal["asc", "desc"]
    """Sort order."""

    page: int
    """Offset by this many pages, of the size of `limit`"""

    query: str
    """Only return dimension values containing this substring."""

    timeframe: SequenceNotStr[str]
    """Timeframe window to limit results by.

    Must be provided as an array query string parameter (e.g. timeframe[]=).

    Accepted formats are...

    - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
    - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`
    """
