# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["BreakdownValue"]


class BreakdownValue(BaseModel):
    field: Optional[str] = None

    negative_impact: int

    total_playing_time: Optional[int] = None

    total_watch_time: Optional[int] = None

    value: float

    views: int
