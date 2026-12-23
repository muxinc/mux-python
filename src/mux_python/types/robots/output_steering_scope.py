# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["OutputSteeringScope"]


class OutputSteeringScope(BaseModel):
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less than end_time. An end_time past the end of the media is clamped to it, and a window that starts at or after the end of the media is rejected. Results remain timestamped against the original media timeline.
    """

    end_time: Optional[float] = None
    """End of the execution window in seconds from the beginning of the media.

    When omitted, the window extends to the end.
    """

    start_time: Optional[float] = None
    """Start of the execution window in seconds from the beginning of the media.

    When omitted, the window starts at the beginning.
    """
