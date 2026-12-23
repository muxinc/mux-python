# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .subview_dimension_value import SubviewDimensionValue

__all__ = ["SubviewDimensionValuesResponse", "Meta"]


class Meta(BaseModel):
    dimension_name: str

    metric: str

    subview_type: str

    unit: str


class SubviewDimensionValuesResponse(BaseModel):
    data: List[SubviewDimensionValue]

    meta: Meta

    timeframe: List[int]

    total_row_count: int
