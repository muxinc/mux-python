# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookGenerateChaptersJob",
    "Parameters",
    "ParametersOutputSteering",
    "Directive",
    "Error",
    "Outputs",
    "OutputsChapter",
    "OutputsAssetUpdates",
    "OutputsAssetUpdatesChapters",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


class ParametersOutputSteering(BaseModel):
    """
    Curated output_steering controls for chapter style, granularity, audience, and brand terminology. These controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    chapter_granularity: Optional[Literal["coarse", "balanced", "fine"]] = None
    """Best-effort guidance for how coarse or fine chapter boundaries should be."""

    chapter_style: Optional[Literal["descriptive", "punchy", "educational", "seo", "platform_neutral"]] = None
    """Best-effort style guidance for generated chapter titles."""


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to generate chapters for."""

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: Optional[str] = None
    """BCP 47 language code for the output chapter titles.

    Auto-detected from the transcript if omitted.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """
    Curated output_steering controls for chapter style, granularity, audience, and
    brand terminology. These controls guide model behavior but do not guarantee
    exact output.
    """

    update_asset_chapters: Optional[bool] = None
    """
    When true, the generated chapters are written back to the Mux asset as a
    chapters text track once the job completes, making them deliverable with the
    asset. Overwrites existing chapters: an asset holds a single chapters track, so
    any chapters track already on the asset is deleted and replaced — including one
    in a different language, and one you created yourself. Best-effort — a failed
    write does not fail the job — so check `asset_updates.chapters` in the job
    outputs for the outcome.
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


class OutputsChapter(BaseModel):
    start_time: float
    """Chapter start time in seconds. The first chapter always starts at 0."""

    title: str
    """Concise chapter title."""


class OutputsAssetUpdatesChapters(BaseModel):
    """What happened when the generated chapters were written back to the Mux asset.

    Present only when update_asset_chapters was true. When status is `failed` and replaced_track_ids is nonempty, deletion succeeded but replacement creation failed, leaving the asset without a chapters track.
    """

    status: Literal["created", "failed"]
    """Outcome of the chapters track write.

    `created` means the asset now carries these chapters. `failed` means the write
    was attempted and errored; the chapters in this response are still valid and can
    be applied manually.
    """

    replaced_track_ids: Optional[List[str]] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    track_id: Optional[str] = None
    """Mux text track ID of the chapters track created on the asset.

    Present when status is `created`.
    """


class OutputsAssetUpdates(BaseModel):
    """Recorded best-effort chapters track update outcome.

    A failed update does not fail the analysis job. Omitted when no outcome was recorded.
    """

    chapters: Optional[OutputsAssetUpdatesChapters] = None
    """What happened when the generated chapters were written back to the Mux asset.

    Present only when update_asset_chapters was true. When status is `failed` and
    replaced_track_ids is nonempty, deletion succeeded but replacement creation
    failed, leaving the asset without a chapters track.
    """


class Outputs(BaseModel):
    """Workflow results. Present when status is completed."""

    chapters: List[OutputsChapter]
    """Generated chapters, ordered by start time."""

    asset_updates: Optional[OutputsAssetUpdates] = None
    """Recorded best-effort chapters track update outcome.

    A failed update does not fail the analysis job. Omitted when no outcome was
    recorded.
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


class WebhookGenerateChaptersJob(BaseModel):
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

    workflow: Literal["generate-chapters"]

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
