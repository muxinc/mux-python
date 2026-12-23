# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .annotation import Annotation

__all__ = ["ListAnnotationsResponse"]


class ListAnnotationsResponse(BaseModel):
    data: List[Annotation]

    total_row_count: int
    """Total number of annotations available"""

    timeframe: Optional[List[int]] = None
    """Start and end unix timestamps for the data range"""
