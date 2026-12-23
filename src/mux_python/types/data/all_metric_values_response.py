# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["AllMetricValuesResponse", "Data", "DataItem"]


class DataItem(BaseModel):
    metric: str

    name: str

    type: str

    value: Optional[float] = None

    measurement: Optional[str] = None


class Data(BaseModel):
    name: str

    ended_views: Optional[int] = None

    items: Optional[List[DataItem]] = None

    metric: Optional[str] = None

    started_views: Optional[int] = None

    total_playing_time: Optional[int] = None

    type: Optional[str] = None

    unique_viewers: Optional[int] = None

    value: Optional[float] = None

    view_count: Optional[int] = None

    watch_time: Optional[int] = None


class AllMetricValuesResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
