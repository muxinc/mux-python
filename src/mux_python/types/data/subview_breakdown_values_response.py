# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .subview_breakdown_value import SubviewBreakdownValue

__all__ = ["SubviewBreakdownValuesResponse", "Meta"]


class Meta(BaseModel):
    group_by: List[str]

    metric: str

    subview_type: str

    unit: str


class SubviewBreakdownValuesResponse(BaseModel):
    data: List[SubviewBreakdownValue]

    meta: Meta

    timeframe: List[int]

    total_row_count: int
