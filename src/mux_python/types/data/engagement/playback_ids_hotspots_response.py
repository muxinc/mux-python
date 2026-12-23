# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel
from ..engagement_hotspots import EngagementHotspots

__all__ = ["PlaybackIdsHotspotsResponse"]


class PlaybackIdsHotspotsResponse(BaseModel):
    data: EngagementHotspots

    timeframe: List[int]

    total_row_count: Optional[int] = None
