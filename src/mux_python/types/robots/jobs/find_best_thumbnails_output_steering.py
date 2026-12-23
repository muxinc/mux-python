# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ..output_steering_scope import OutputSteeringScope

__all__ = ["FindBestThumbnailsOutputSteering"]


class FindBestThumbnailsOutputSteering(BaseModel):
    """
    Curated output_steering controls for execution scope, thumbnail scoring strategy, explicit user intent, audience, campaign style, and scoring priorities. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort scoring guidance.

    Does not change the output schema.
    """

    campaign_style: Optional[str] = None
    """
    Short description of the campaign/channel thumbnail style to prefer when
    supported by the frame.
    """

    looking_for: Optional[str] = None
    """
    Open-ended description of what the user is explicitly looking for in candidate
    thumbnails. Best-effort guidance only.
    """

    scope: Optional[OutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    scoring_priorities: Optional[
        List[Literal["focus", "face_or_action", "composition", "contrast_color", "brand_fit"]]
    ] = None
    """Rubric criteria to emphasize in close calls. Best-effort guidance only."""

    selection_strategy: Optional[
        Literal["face_or_action", "clean_composition", "high_contrast", "brand_safe", "campaign_thumbnail"]
    ] = None
    """Best-effort guidance for what kind of thumbnail candidate should score highest."""
