# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["MetricListResponse", "Data"]


class Data(BaseModel):
    display_name: str

    name: str


class MetricListResponse(BaseModel):
    data: List[Data]

    timeframe: List[int]

    total_row_count: Optional[int] = None
