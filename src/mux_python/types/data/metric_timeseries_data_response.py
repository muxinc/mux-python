# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional

from ..._models import BaseModel

__all__ = ["MetricTimeseriesDataResponse", "Meta"]


class Meta(BaseModel):
    aggregation: Optional[str] = None

    granularity: Optional[str] = None


class MetricTimeseriesDataResponse(BaseModel):
    data: List[List[Union[str, Optional[float]]]]

    meta: Meta

    timeframe: List[int]

    total_row_count: int
