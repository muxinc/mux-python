# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["InsightsResponse", "Data", "Meta"]


class Data(BaseModel):
    filter_column: str

    filter_value: Optional[str] = None

    metric: float

    negative_impact_score: float

    total_playing_time: Optional[int] = None

    total_views: int

    total_watch_time: Optional[int] = None


class Meta(BaseModel):
    aggregation: Optional[str] = None

    granularity: Optional[str] = None


class InsightsResponse(BaseModel):
    data: List[Data]

    meta: Meta

    timeframe: List[int]

    total_row_count: int
