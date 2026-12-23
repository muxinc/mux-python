# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["MetricGetHistogramTimeseriesResponse", "Data", "DataBucketValue", "Meta", "MetaBucket"]


class DataBucketValue(BaseModel):
    count: int

    percentage: float


class Data(BaseModel):
    average: Optional[float] = None

    bucket_values: List[DataBucketValue]

    max_percentage: float

    median: Optional[float] = None

    p95: Optional[float] = None

    sum: int

    timestamp: str


class MetaBucket(BaseModel):
    end: Optional[int] = None

    start: int


class Meta(BaseModel):
    bucket_unit: str

    buckets: List[MetaBucket]


class MetricGetHistogramTimeseriesResponse(BaseModel):
    data: List[Data]

    meta: Meta

    timeframe: List[int]

    total_row_count: Optional[int] = None
