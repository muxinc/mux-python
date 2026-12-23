# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel
from ..engagement_heatmap import EngagementHeatmap

__all__ = ["PlaybackIdsHeatmapResponse"]


class PlaybackIdsHeatmapResponse(BaseModel):
    data: EngagementHeatmap

    timeframe: List[int]

    total_row_count: Optional[int] = None
