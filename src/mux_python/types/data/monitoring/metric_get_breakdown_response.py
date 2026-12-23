# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["MetricGetBreakdownResponse", "Data"]


class Data(BaseModel):
    concurrent_viewers: int

    metric_value: Optional[float] = None

    negative_impact: int

    starting_up_viewers: int

    value: Optional[str] = None

    display_value: Optional[str] = None


class MetricGetBreakdownResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
