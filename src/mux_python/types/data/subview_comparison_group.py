# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .subview_breakdown_value import SubviewBreakdownValue

__all__ = ["SubviewComparisonGroup"]


class SubviewComparisonGroup(BaseModel):
    dimension_value: str

    values: List[SubviewBreakdownValue]
