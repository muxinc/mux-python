# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookFindKeyMomentsJob",
    "Parameters",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "ParametersOutputSteeringTopicTaxonomy",
    "ParametersOutputSteeringTopicTaxonomyValue",
    "ParametersTargetDuration",
    "Directive",
    "Error",
    "Outputs",
    "OutputsMoment",
    "OutputsMomentCue",
    "OutputsMomentNotableVisualConcept",
    "OutputsMomentQuotableSegment",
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


class ParametersOutputSteeringTopicTaxonomyValue(BaseModel):
    label: str
    """Canonical taxonomy value to prefer when supported by the source content."""

    aliases: Optional[List[str]] = None
    """Accepted alternate names that should normalize to the canonical label."""

    description: Optional[str] = None
    """Short explanation of when this value applies."""


class ParametersOutputSteeringTopicTaxonomy(BaseModel):
    """
    Controlled vocabulary used as best-effort guidance for generated labels and concepts.
    """

    allow_other: bool
    """When false, the model should prefer values from the taxonomy.

    When true, non-taxonomy values may be used when no taxonomy value applies.
    """

    values: List[ParametersOutputSteeringTopicTaxonomyValue]
    """Controlled vocabulary values used as best-effort model guidance."""

    name: Optional[str] = None
    """Optional customer-facing name for the taxonomy."""


class ParametersOutputSteering(BaseModel):
    """
    Curated output_steering controls for execution scope, selection strategy, title style, audience, taxonomy, and rubric tie-breakers. Scope is enforced; other controls guide model behavior but do not guarantee exact output.
    """

    audience: Optional[str] = None
    """Intended audience used as best-effort model guidance.

    Does not change the output schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    rubric_priorities: Optional[
        List[Literal["clarity_in_isolation", "emotional_intensity", "novelty", "soundbite_quality"]]
    ] = None
    """Rubric dimensions to use as tie-breakers after applying selection strategy.

    Best-effort guidance only.
    """

    scope: Optional[ParametersOutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    selection_strategy: Optional[
        Literal["standalone_hooks", "educational_takeaways", "story_beats", "product_moments", "speaker_highlights"]
    ] = None
    """Best-effort guidance for what qualifies as a strong standalone key moment."""

    title_style: Optional[Literal["descriptive", "punchy", "educational", "social"]] = None
    """Best-effort title style guidance for generated moment titles."""

    topic_taxonomy: Optional[ParametersOutputSteeringTopicTaxonomy] = None
    """
    Controlled vocabulary used as best-effort guidance for generated labels and
    concepts.
    """


class ParametersTargetDuration(BaseModel):
    """Preferred highlight duration range in seconds.

    Best-effort guidance, with millisecond precision.
    """

    max: float
    """Preferred maximum highlight duration in seconds, with millisecond precision."""

    min: float
    """Preferred minimum highlight duration in seconds, with millisecond precision."""


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to analyze."""

    max_moments: Optional[int] = None
    """Maximum number of key moments to extract.

    When omitted, defaults to 10 for assets up to one hour and 25 for longer assets.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """
    Curated output_steering controls for execution scope, selection strategy, title
    style, audience, taxonomy, and rubric tie-breakers. Scope is enforced; other
    controls guide model behavior but do not guarantee exact output.
    """

    target_duration: Optional[ParametersTargetDuration] = None
    """Preferred highlight duration range in seconds.

    Best-effort guidance, with millisecond precision.
    """

    use_shots: Optional[bool] = None
    """Controls whether video assets are analyzed using Mux shots.

    When true, shots are generated or reused and visual evidence drives selection.
    When false or omitted, selection uses transcript evidence and the asset must
    have a caption track. Not supported for audio-only assets.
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


class OutputsMomentCue(BaseModel):
    end_time: float
    """Cue end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Cue start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    text: str
    """Transcript text for this cue."""


class OutputsMomentNotableVisualConcept(BaseModel):
    concept: str
    """Multi-word visual concept (2-5 words)."""

    rationale: str
    """Brief explanation of the relevance score."""

    score: float
    """
    Relevance score from 0.0 to 1.0 measuring how important the visual concept is to
    the moment's available evidence.
    """


class OutputsMomentQuotableSegment(BaseModel):
    """Best short, verbatim quote from within this moment.

    Omitted when the selected video moment has no source-grounded transcript quote.
    """

    text: str
    """Verbatim transcript quote selected from within the key moment."""

    time: float
    """Quote start timestamp in seconds on the original asset timeline.

    Fractional seconds are supported.
    """


class OutputsMoment(BaseModel):
    audible_narrative: str
    """One-sentence summary of what is being said during the moment.

    Empty when no transcript evidence is available.
    """

    cues: List[OutputsMomentCue]
    """Contiguous transcript segments that comprise this moment.

    Empty when video selection identifies the moment without transcript evidence.
    """

    end_time: float
    """Key moment end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    notable_audible_concepts: List[str]
    """Multi-word descriptive phrases (2-5 words each) capturing key audible concepts.

    Empty when no transcript evidence is available.
    """

    overall_score: float
    """
    Weighted quality score from 0.0 to 1.0 based on the audible and/or visual
    evidence available to the selected analysis mode.
    """

    start_time: float
    """Key moment start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Short catchy title for the moment (3-8 words)."""

    notable_visual_concepts: Optional[List[OutputsMomentNotableVisualConcept]] = None
    """Scored visual concepts extracted from sampled frames.

    Present for video assets only.
    """

    quotable_segment: Optional[OutputsMomentQuotableSegment] = None
    """Best short, verbatim quote from within this moment.

    Omitted when the selected video moment has no source-grounded transcript quote.
    """

    visual_narrative: Optional[str] = None
    """One-sentence summary of what is visually happening.

    Present for video assets only.
    """


class Outputs(BaseModel):
    """Workflow results. Present when status is completed."""

    moments: List[OutputsMoment]
    """
    Extracted key moments, ordered by their absolute position on the original asset
    timeline.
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


class WebhookFindKeyMomentsJob(BaseModel):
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

    workflow: Literal["find-key-moments"]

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
