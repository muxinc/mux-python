# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from .action_on_flagged import ActionOnFlagged
from .moderate_output_steering import ModerateOutputSteering

__all__ = ["ModerateJobParameters", "Thresholds"]


class Thresholds(BaseModel):
    """Score thresholds that determine whether content is flagged.

    When combined with sampling_interval or max_samples, the exceeds_threshold flag reflects whether any category's highest observed score exceeds its configured threshold. Defaults to {sexual: 0.7, violence: 0.8}.
    """

    sexual: Optional[float] = None
    """Score threshold for sexual content.

    Content scoring above this value triggers exceeds_threshold.
    """

    violence: Optional[float] = None
    """Score threshold for violent content.

    Content scoring above this value triggers exceeds_threshold.
    """


class ModerateJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to moderate."""

    include_transcript: Optional[bool] = None
    """
    Whether to moderate the asset's caption transcript in addition to sampled
    thumbnails. Applies to video assets with a ready caption track; audio-only
    assets are always moderated on their transcript. Set to false to moderate
    thumbnails only.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript. If no ready track matches, the
    request is rejected. Ignored for video assets when include_transcript is false.
    """

    max_samples: Optional[int] = None
    """Maximum number of thumbnails to sample.

    Acts as a cap — if sampling_interval produces fewer samples than this limit, the
    interval is respected; otherwise samples are evenly distributed with first and
    last frames pinned.
    """

    on_flagged: Optional[ActionOnFlagged] = None
    """Optional action taken automatically when exceeds_threshold is true.

    When omitted, the job only reports scores and takes no action. Note: in a
    directive run that targets the same asset with other workflows, deleting
    playback IDs can break sibling workflows that need a playback ID.
    """

    output_steering: Optional[ModerateOutputSteering] = None
    """Curated controls that optionally restrict moderation to an asset time range."""

    sampling_interval: Optional[int] = None
    """Interval, in seconds, between sampled thumbnails.

    Minimum 5 seconds. When max_samples is also set, the actual sampling density is
    the more restrictive of the two constraints.
    """

    thresholds: Optional[Thresholds] = None
    """Score thresholds that determine whether content is flagged.

    When combined with sampling_interval or max_samples, the exceeds_threshold flag
    reflects whether any category's highest observed score exceeds its configured
    threshold. Defaults to {sexual: 0.7, violence: 0.8}.
    """
