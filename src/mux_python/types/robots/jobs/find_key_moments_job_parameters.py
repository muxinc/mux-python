# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from .find_key_moments_output_steering import FindKeyMomentsOutputSteering
from .find_key_moments_target_duration import FindKeyMomentsTargetDuration

__all__ = ["FindKeyMomentsJobParameters"]


class FindKeyMomentsJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to analyze."""

    max_moments: Optional[int] = None
    """Maximum number of key moments to extract.

    When omitted, defaults to 10 for assets up to one hour and 25 for longer assets.
    """

    output_steering: Optional[FindKeyMomentsOutputSteering] = None
    """
    Curated output_steering controls for execution scope, selection strategy, title
    style, audience, taxonomy, and rubric tie-breakers. Scope is enforced; other
    controls guide model behavior but do not guarantee exact output.
    """

    target_duration: Optional[FindKeyMomentsTargetDuration] = None
    """Preferred highlight duration range in seconds.

    Best-effort guidance, with millisecond precision.
    """

    use_shots: Optional[bool] = None
    """Controls whether video assets are analyzed using Mux shots.

    When true, shots are generated or reused and visual evidence drives selection.
    When false or omitted, selection uses transcript evidence and the asset must
    have a caption track. Not supported for audio-only assets.
    """
