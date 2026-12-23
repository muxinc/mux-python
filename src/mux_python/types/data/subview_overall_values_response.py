# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["SubviewOverallValuesResponse", "Data", "Meta"]


class Data(BaseModel):
    metric_value: float


class Meta(BaseModel):
    metric: str

    subview_type: str

    unit: str


class SubviewOverallValuesResponse(BaseModel):
    data: Data

    meta: Meta

    timeframe: List[int]

    total_row_count: Optional[int] = None
    """Always `null` for this endpoint — a single aggregate value has no row count."""
