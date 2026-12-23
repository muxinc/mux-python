# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookModerateJob",
    "Parameters",
    "ParametersOnFlagged",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "ParametersThresholds",
    "Directive",
    "Error",
    "Outputs",
    "OutputsMaxScores",
    "OutputsThumbnailModeration",
    "OutputsThumbnailScore",
    "OutputsTranscriptModeration",
    "OutputsTranscriptScore",
    "OutputsFlaggedAction",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


class ParametersOnFlagged(BaseModel):
    """Optional action taken automatically when exceeds_threshold is true.

    When omitted, the job only reports scores and takes no action. Note: in a directive run that targets the same asset with other workflows, deleting playback IDs can break sibling workflows that need a playback ID.
    """

    action: Literal["delete_playback_ids"]
    """Action to take when exceeds_threshold is true.

    "delete_playback_ids" deletes every playback ID on the asset, making it
    unplayable while preserving the underlying asset so it can be re-published or
    reviewed.
    """


class ParametersOutputSteeringScope(BaseModel):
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


class ParametersOutputSteering(BaseModel):
    """Curated controls that optionally restrict moderation to an asset time range."""

    scope: Optional[ParametersOutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """


class ParametersThresholds(BaseModel):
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


class Parameters(BaseModel):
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

    on_flagged: Optional[ParametersOnFlagged] = None
    """Optional action taken automatically when exceeds_threshold is true.

    When omitted, the job only reports scores and takes no action. Note: in a
    directive run that targets the same asset with other workflows, deleting
    playback IDs can break sibling workflows that need a playback ID.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """Curated controls that optionally restrict moderation to an asset time range."""

    sampling_interval: Optional[int] = None
    """Interval, in seconds, between sampled thumbnails.

    Minimum 5 seconds. When max_samples is also set, the actual sampling density is
    the more restrictive of the two constraints.
    """

    thresholds: Optional[ParametersThresholds] = None
    """Score thresholds that determine whether content is flagged.

    When combined with sampling_interval or max_samples, the exceeds_threshold flag
    reflects whether any category's highest observed score exceeds its configured
    threshold. Defaults to {sexual: 0.7, violence: 0.8}.
    """


class Directive(BaseModel):
    """The directive run that dispatched this job.

    Absent for jobs created via direct API POST.
    """

    id: str
    """ID of the directive that dispatched this job."""

    run_id: str
    """ID of the specific directive run that dispatched this job."""


class Error(BaseModel):
    message: str
    """Human-readable public error message."""

    type: str
    """Stable public error category identifier.

    New types may be added, so handle unknown values.
    """

    code: Optional[str] = None
    """Identifies the specific condition that failed, when it has a public code.

    Absent for other failures. New codes may be added, so handle unknown values.
    """

    retryable: Optional[bool] = None
    """Whether retrying this job may resolve the error."""


class OutputsMaxScores(BaseModel):
    """
    Highest scores across every moderated thumbnail and transcript window for each category.
    """

    sexual: float

    violence: float


class OutputsThumbnailModeration(BaseModel):
    """Outcome of thumbnail moderation."""

    status: Literal["completed", "skipped", "failed"]
    """
    "completed" if at least one thumbnail was moderated, "skipped" if nothing could
    be moderated on this surface (see skip_reason), "failed" if every thumbnail
    errored so this surface contributed no scores.
    """

    skip_message: Optional[str] = None
    """Present only when status is "skipped".

    Human-readable explanation of skip_reason.
    """

    skip_reason: Optional[Literal["no_video_track", "no_video_in_scope"]] = None
    """Present only when status is "skipped".

    Machine-readable reason nothing was moderated.
    """


class OutputsThumbnailScore(BaseModel):
    sexual: float
    """Sexual content score from 0.0 to 1.0."""

    time: float
    """Time in seconds of the thumbnail within the video."""

    violence: float
    """Violence content score from 0.0 to 1.0."""


class OutputsTranscriptModeration(BaseModel):
    """Outcome of transcript moderation."""

    status: Literal["completed", "skipped", "failed"]
    """
    "completed" if at least one transcript window was moderated, "skipped" if
    nothing could be moderated on this surface (see skip_reason), "failed" if every
    transcript window errored so this surface contributed no scores.
    """

    skip_message: Optional[str] = None
    """Present only when status is "skipped".

    Human-readable explanation of skip_reason.
    """

    skip_reason: Optional[Literal["no_ready_text_track", "no_cues", "disabled"]] = None
    """Present only when status is "skipped".

    Machine-readable reason nothing was moderated.
    """


class OutputsTranscriptScore(BaseModel):
    end_time: float
    """Time in seconds where the moderated transcript window ends."""

    sexual: float
    """Sexual content score from 0.0 to 1.0."""

    start_time: float
    """Time in seconds where the moderated transcript window starts."""

    violence: float
    """Violence content score from 0.0 to 1.0."""


class OutputsFlaggedAction(BaseModel):
    """Present only when on_flagged was set and exceeds_threshold was true.

    Records the action taken and which playback IDs were deleted.
    """

    action: Literal["delete_playback_ids"]

    deleted_playback_ids: List[str]
    """
    Playback IDs that were deleted from the asset because it exceeded the threshold.
    """


class Outputs(BaseModel):
    """Workflow results. Present when status is completed."""

    exceeds_threshold: bool
    """True if any category's max score exceeds its configured threshold."""

    max_scores: OutputsMaxScores
    """
    Highest scores across every moderated thumbnail and transcript window for each
    category.
    """

    thumbnail_moderation: OutputsThumbnailModeration
    """Outcome of thumbnail moderation."""

    thumbnail_scores: List[OutputsThumbnailScore]
    """Per-thumbnail moderation scores. Empty for audio-only assets."""

    transcript_moderation: OutputsTranscriptModeration
    """Outcome of transcript moderation."""

    transcript_scores: List[OutputsTranscriptScore]
    """Per-window transcript moderation scores.

    Empty when transcript moderation was skipped.
    """

    flagged_action: Optional[OutputsFlaggedAction] = None
    """Present only when on_flagged was set and exceeds_threshold was true.

    Records the action taken and which playback IDs were deleted.
    """


class ResourcesAsset_LinksSelf(BaseModel):
    href: str
    """URL to the Mux asset resource."""


class ResourcesAsset_Links(BaseModel):
    """Hypermedia links for the asset."""

    self: ResourcesAsset_LinksSelf


class ResourcesAssetMeta(BaseModel):
    """Mux asset metadata, if available."""

    creator_id: Optional[str] = None
    """Creator identifier from Mux metadata."""

    external_id: Optional[str] = None
    """External identifier from Mux metadata."""

    title: Optional[str] = None
    """Asset title from Mux metadata."""


class ResourcesAsset(BaseModel):
    id: str
    """Mux asset ID."""

    api_links: ResourcesAsset_Links = FieldInfo(alias="_links")
    """Hypermedia links for the asset."""

    meta: Optional[ResourcesAssetMeta] = None
    """Mux asset metadata, if available."""

    passthrough: Optional[str] = None
    """Passthrough string from the Mux asset."""


class Resources(BaseModel):
    """Related Mux resources linked to this job."""

    assets: List[ResourcesAsset]
    """Mux assets associated with this job."""


class WebhookModerateJob(BaseModel):
    """Version 1 job delivered in the Mux webhook event data field.

    The event type identifies its workflow and transition.
    """

    id: str
    """Unique job identifier."""

    created_at: int
    """Unix timestamp (seconds) when the job was created."""

    parameters: Parameters

    status: Literal["pending", "processing", "completed", "errored", "cancelled"]
    """Current job status."""

    units_consumed: int
    """Number of Mux AI units consumed by this job."""

    updated_at: int
    """Unix timestamp (seconds) of the job's last state transition (e.g.

    when it started processing or reached a terminal state).
    """

    workflow: Literal["moderate"]

    directive: Optional[Directive] = None
    """The directive run that dispatched this job.

    Absent for jobs created via direct API POST.
    """

    errors: Optional[List[Error]] = None
    """Error details. Present when status is 'errored'."""

    outputs: Optional[Outputs] = None
    """Workflow results. Present when status is completed."""

    passthrough: Optional[str] = None
    """Arbitrary string supplied at creation, returned as-is."""

    resources: Optional[Resources] = None
    """Related Mux resources linked to this job."""
