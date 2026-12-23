# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from ..output_steering_scope import OutputSteeringScope

__all__ = ["AskQuestionsOutputSteering"]


class AskQuestionsOutputSteering(BaseModel):
    """
    Curated controls that optionally restrict question answering to an asset time range.
    """

    scope: Optional[OutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """
