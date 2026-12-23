# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from .subview_breakdown_timeseries_datapoint import SubviewBreakdownTimeseriesDatapoint

__all__ = ["SubviewBreakdownTimeseriesResponse", "Meta"]


class Meta(BaseModel):
    complete_through: datetime

    group_by: List[str]

    metric: str

    subview_type: str

    time_granularity: Literal["hour", "day"]

    unit: str


class SubviewBreakdownTimeseriesResponse(BaseModel):
    data: List[SubviewBreakdownTimeseriesDatapoint]

    meta: Meta

    timeframe: List[int]

    total_row_count: int
    """Number of time buckets in `data`."""
