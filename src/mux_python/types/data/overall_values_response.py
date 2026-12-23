# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["OverallValuesResponse", "Data", "Meta"]


class Data(BaseModel):
    total_playing_time: Optional[int] = None

    total_views: int

    total_watch_time: Optional[int] = None

    value: float


class Meta(BaseModel):
    aggregation: Optional[str] = None

    granularity: Optional[str] = None


class OverallValuesResponse(BaseModel):
    data: Data

    meta: Meta

    timeframe: List[int]

    total_row_count: Optional[int] = None
