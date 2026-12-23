# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["EngagementHeatmap"]


class EngagementHeatmap(BaseModel):
    heatmap: List[float]
    """
    Per-bucket engagement values across the content timeline, ordered from the start
    to the end of the content. The number of buckets is dynamic (between 10
    and 1000) and scales with the content duration.
    """

    asset_id: Optional[str] = None
    """The asset ID for which the heatmap was calculated.

    Omitted if the heatmap is associated with a video_id or playback_id.
    """

    playback_id: Optional[str] = None
    """The playback ID for which the heatmap was calculated.

    Omitted if the heatmap is associated with a video_id or asset_id.
    """

    video_id: Optional[str] = None
    """The video ID for which the heatmap was calculated.

    Omitted if the heatmap is associated with a playback_id or asset_id.
    """
