# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["DimensionsResponse", "Data"]


class Data(BaseModel):
    advanced: List[str]

    basic: List[str]


class DimensionsResponse(BaseModel):
    data: Data

    timeframe: List[int]

    total_row_count: Optional[int] = None
