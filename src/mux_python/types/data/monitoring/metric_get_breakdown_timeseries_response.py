# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["MetricGetBreakdownTimeseriesResponse", "Data", "DataValue"]


class DataValue(BaseModel):
    concurrent_viewers: int

    metric_value: Optional[float] = None

    starting_up_viewers: int

    value: Optional[str] = None


class Data(BaseModel):
    date: str

    values: List[DataValue]


class MetricGetBreakdownTimeseriesResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
