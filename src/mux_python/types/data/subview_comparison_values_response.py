# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .subview_comparison_group import SubviewComparisonGroup

__all__ = ["SubviewComparisonValuesResponse", "Meta"]


class Meta(BaseModel):
    dimension: str

    group_by: List[str]

    metric: str

    subview_type: str

    unit: str


class SubviewComparisonValuesResponse(BaseModel):
    data: List[SubviewComparisonGroup]

    meta: Meta

    timeframe: List[int]

    total_row_count: int
    """Number of dimension-value groups in `data`."""
