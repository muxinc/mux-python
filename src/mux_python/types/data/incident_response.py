# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .incident import Incident
from ..._models import BaseModel

__all__ = ["IncidentResponse"]


class IncidentResponse(BaseModel):
    data: Incident

    timeframe: List[int]

    total_row_count: Optional[int] = None
