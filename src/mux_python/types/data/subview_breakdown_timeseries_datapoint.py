# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from .subview_breakdown_value import SubviewBreakdownValue

__all__ = ["SubviewBreakdownTimeseriesDatapoint"]


class SubviewBreakdownTimeseriesDatapoint(BaseModel):
    date: datetime

    status: Literal["complete", "partial"]

    values: List[SubviewBreakdownValue]
