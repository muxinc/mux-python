# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["MetricGetTimeseriesResponse", "Data"]


class Data(BaseModel):
    concurrent_viewers: int

    date: str

    value: Optional[float] = None


class MetricGetTimeseriesResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
