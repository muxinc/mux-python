# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .hotspot import Hotspot
from ..._models import BaseModel

__all__ = ["EngagementHotspots"]


class EngagementHotspots(BaseModel):
    hotspots: List[Hotspot]

    asset_id: Optional[str] = None
    """The asset ID for which the hotspots were calculated.

    Omitted if the hotspots are associated with a video_id or playback_id.
    """

    playback_id: Optional[str] = None
    """The playback ID for which the hotspots were calculated.

    Omitted if the hotspots are associated with a video_id or asset_id.
    """

    video_id: Optional[str] = None
    """The video ID for which the hotspots were calculated.

    Omitted if the hotspots are associated with a playback_id or asset_id.
    """
