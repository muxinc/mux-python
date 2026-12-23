# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from ...._types import SequenceNotStr

__all__ = ["MetricGetTimeseriesParams"]


class MetricGetTimeseriesParams(TypedDict, total=False):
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

    timestamp: int
    """Timestamp to use as the start of the timeseries data.

    This value must be provided as a unix timestamp. Defaults to 30 minutes ago.
    """
