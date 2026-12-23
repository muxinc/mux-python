# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["DimensionValue"]


class DimensionValue(BaseModel):
    total_count: int

    value: Optional[str] = None
