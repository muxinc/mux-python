# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookSummarizeJob",
    "Parameters",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "ParametersOutputSteeringTagTaxonomy",
    "ParametersOutputSteeringTagTaxonomyValue",
    "Directive",
    "Error",
    "Outputs",
    "OutputsAssetUpdates",
    "OutputsAssetUpdatesTitle",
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


class ParametersOutputSteeringTagTaxonomyValue(BaseModel):
    label: str
    """Canonical tag value to prefer in generated tags, up to 100 characters."""

    aliases: Optional[List[str]] = None
    """Accepted alternate names that should normalize to the canonical label.

    Up to 10 aliases, each up to 100 characters.
    """

    description: Optional[str] = None
    """Short explanation of when this tag applies, up to 300 characters."""


class ParametersOutputSteeringTagTaxonomy(BaseModel):
    """Controlled vocabulary for tag generation.

    This steers tags and may be deterministically filtered after generation. Supports up to 50 values and 2000 serialized characters.
    """

    allow_other: bool
    """When false, generated tags are filtered to taxonomy labels and aliases.

    When true, unmatched tags may remain.
    """

    values: List[ParametersOutputSteeringTagTaxonomyValue]
    """Controlled vocabulary values for generated tags. Supports 1-50 values."""

    name: Optional[str] = None
    """Optional customer-facing name for the taxonomy, up to 100 characters."""


class ParametersOutputSteering(BaseModel):
    """
    Curated output_steering controls for execution scope, summary style, audience, brand terminology, and tag taxonomy. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    scope: Optional[ParametersOutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    summary_style: Optional[Literal["concise", "detailed", "editorial"]] = None
    """Best-effort style guidance for the generated title and description."""

    tag_taxonomy: Optional[ParametersOutputSteeringTagTaxonomy] = None
    """Controlled vocabulary for tag generation.

    This steers tags and may be deterministically filtered after generation.
    Supports up to 50 values and 2000 serialized characters.
    """


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to summarize."""

    description_length: Optional[int] = None
    """Maximum description length in words."""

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
    """BCP 47 language code for the generated summary output (e.g.

    "en", "fr", "ja"). Auto-detected from the transcript if omitted.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """
    Curated output_steering controls for execution scope, summary style, audience,
    brand terminology, and tag taxonomy. Scope is enforced; other controls guide
    model behavior but do not guarantee exact output.
    """

    tag_count: Optional[int] = None
    """Maximum number of tags to include in the generated output. Defaults to 10."""

    title_length: Optional[int] = None
    """Maximum title length in words."""

    tone: Optional[Literal["neutral", "playful", "professional"]] = None
    """Tone for the generated summary.

    "neutral" for straightforward analysis, "playful" for witty and conversational,
    "professional" for executive-level reporting.
    """

    update_asset_meta: Optional[bool] = None
    """
    When true, the generated title is written to the Mux asset's metadata
    (asset.meta.title) once the summary completes. Defaults to false. Best-effort: a
    metadata-write failure does not fail the summary. Check
    outputs.asset_updates.title for the outcome.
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


class OutputsAssetUpdatesTitle(BaseModel):
    status: Literal["updated", "failed"]
    """Outcome of the requested asset title update."""


class OutputsAssetUpdates(BaseModel):
    """Recorded asset title update outcome.

    Omitted when no outcome was recorded, including historical jobs.
    """

    title: Optional[OutputsAssetUpdatesTitle] = None


class Outputs(BaseModel):
    """Workflow results. Present when status is completed."""

    description: str
    """Generated description of the video content (typically 2-4 sentences)."""

    tags: List[str]
    """Generated keyword tags for the video."""

    title: str
    """Generated title capturing the essence of the video."""

    asset_updates: Optional[OutputsAssetUpdates] = None
    """Recorded asset title update outcome.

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


class WebhookSummarizeJob(BaseModel):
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

    workflow: Literal["summarize"]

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
