# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookFindBestThumbnailsJob",
    "Parameters",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "Directive",
    "Error",
    "Outputs",
    "OutputsBestThumbnail",
    "OutputsBestThumbnailSubscores",
    "OutputsAssetUpdates",
    "OutputsAssetUpdatesThumbnail",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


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

    scope: Optional[ParametersOutputSteeringScope] = None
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


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to find thumbnails for."""

    max_thumbnails: Optional[int] = None
    """Maximum number of candidate thumbnails to return (1-5). Defaults to 5."""

    output_steering: Optional[ParametersOutputSteering] = None
    """
    Curated output_steering controls for execution scope, thumbnail scoring
    strategy, explicit user intent, audience, campaign style, and scoring
    priorities. Scope is enforced; other controls guide model behavior but do not
    guarantee exact output.
    """

    update_asset_thumbnail: Optional[bool] = None
    """
    When true, the highest-scoring thumbnail's timestamp is written to the Mux
    asset's thumbnail_time once the job completes, making that frame the asset's
    default poster image. The new thumbnail will appear for some clients sooner than
    others, depending on local cache settings. Defaults to false.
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


class OutputsBestThumbnailSubscores(BaseModel):
    """Per-category quality scores."""

    brand_fit: float
    """Alignment with brand guidelines score (0-1)."""

    composition: float
    """Visual composition and framing quality score (0-1)."""

    contrast_color: float
    """Color contrast and vibrancy score (0-1)."""

    face_or_action: float
    """Presence of faces or dynamic action score (0-1)."""

    focus: float
    """Sharpness and focus quality score (0-1)."""


class OutputsBestThumbnail(BaseModel):
    description: str
    """AI-generated description of the frame content."""

    overall: float
    """Overall quality score from 0 to 1."""

    subscores: OutputsBestThumbnailSubscores
    """Per-category quality scores."""

    time: float
    """Absolute frame timestamp in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    alt_text: Optional[str] = None
    """
    Suggested alternative text for the candidate thumbnail image, suitable for use
    with the thumbnail URL in an accessible UI.
    """


class OutputsAssetUpdatesThumbnail(BaseModel):
    status: Literal["updated", "failed"]
    """Outcome of the requested asset thumbnail update."""


class OutputsAssetUpdates(BaseModel):
    """Recorded asset thumbnail update outcome.

    Omitted when no outcome was recorded, including historical jobs.
    """

    thumbnail: Optional[OutputsAssetUpdatesThumbnail] = None


class Outputs(BaseModel):
    """Workflow results. Present when status is completed."""

    best_thumbnails: List[OutputsBestThumbnail]
    """Selected thumbnails, ordered best to worst by overall quality score."""

    asset_updates: Optional[OutputsAssetUpdates] = None
    """Recorded asset thumbnail update outcome.

    Omitted when no outcome was recorded, including historical jobs.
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


class WebhookFindBestThumbnailsJob(BaseModel):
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

    workflow: Literal["find-best-thumbnails"]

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
