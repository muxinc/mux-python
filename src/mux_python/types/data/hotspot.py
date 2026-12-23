# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["Hotspot"]


class Hotspot(BaseModel):
    end_ms: int
    """
    End of the hotspot (exclusive), in milliseconds from the beginning of the
    content.
    """

    score: float
    """Engagement score for the hotspot, between 0 and 1.

    Higher scores indicate more engaging moments; lower scores indicate less
    engaging moments (cold spots).
    """

    start_ms: int
    """Start of the hotspot, in milliseconds from the beginning of the content."""
