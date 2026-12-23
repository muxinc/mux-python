# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["SubviewDimensionsResponse", "Data"]


class Data(BaseModel):
    subview: List[str]

    view: List[str]


class SubviewDimensionsResponse(BaseModel):
    data: Data

    total_row_count: Optional[int] = None
    """
    Always `null` for this endpoint, matching `GET /data/v1/dimensions`, which also
    never computes a row count.
    """
