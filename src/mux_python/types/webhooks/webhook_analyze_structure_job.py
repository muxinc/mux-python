# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookAnalyzeStructureJob",
    "Parameters",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "ParametersOutputSteeringTopicTaxonomy",
    "ParametersOutputSteeringTopicTaxonomyValue",
    "Directive",
    "Error",
    "Outputs",
    "OutputsChapter",
    "OutputsKeyMoment",
    "OutputsKeyMomentCue",
    "OutputsKeyMomentNotableVisualConcept",
    "OutputsKeyMomentQuotableSegment",
    "OutputsScene",
    "OutputsSceneCue",
    "OutputsSceneNotableVisualConcept",
    "OutputsSceneShot",
    "OutputsAssetUpdates",
    "OutputsAssetUpdatesChapters",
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
    Curated controls that restrict Analyze Structure execution or guide its generated metadata without exposing raw prompt editing. The scope start is inclusive, the end is exclusive, and returned timestamps remain absolute.
    """

    audience: Optional[str] = None
    """
    Intended audience used as best-effort guidance without changing the output
    schema.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    granularity: Optional[Literal["coarse", "balanced", "fine"]] = None
    """Best-effort guidance that moves scene and chapter density together."""

    scope: Optional[ParametersOutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    topic_taxonomy: Optional[ParametersOutputSteeringTopicTaxonomy] = None
    """
    Controlled vocabulary used as best-effort guidance for generated labels and
    concepts.
    """


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to analyze."""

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
    """BCP 47 language code for generated text.

    Auto-detected from available evidence when omitted. Transcript cues and verbatim
    quotes remain in their source language.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """
    Curated controls that restrict Analyze Structure execution or guide its
    generated metadata without exposing raw prompt editing. The scope start is
    inclusive, the end is exclusive, and returned timestamps remain absolute.
    """

    update_asset_chapters: Optional[bool] = None
    """When true, replaces or creates the asset's chapters track after analysis.

    Defaults to false. Best-effort: a chapters-write failure does not fail the
    analysis. Check outputs.asset_updates.chapters for the outcome.
    """

    update_asset_meta: Optional[bool] = None
    """When true, writes the generated title to asset.meta.title after analysis.

    Defaults to false. Best-effort: a metadata-write failure does not fail the
    analysis. Check outputs.asset_updates.title for the outcome.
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
    end_time: float
    """Chapter end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Chapter start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Concise chapter title."""


class OutputsKeyMomentCue(BaseModel):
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


class OutputsKeyMomentNotableVisualConcept(BaseModel):
    concept: str
    """Evidence-grounded visual concept containing 2-5 words."""

    rationale: str
    """Brief explanation of the relevance score."""

    score: float
    """Relevance score from 0.0 to 1.0."""


class OutputsKeyMomentQuotableSegment(BaseModel):
    """Best short verbatim quote from the moment when one is supported."""

    text: str
    """Verbatim transcript quote selected from the key moment."""

    time: float
    """Quote start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """


class OutputsKeyMoment(BaseModel):
    cues: List[OutputsKeyMomentCue]
    """Transcript cues overlapping this key moment.

    Empty when no usable transcript evidence is available.
    """

    end_time: float
    """Key moment end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    overall_score: float
    """Overall evidence-grounded quality score from 0.0 to 1.0."""

    start_time: float
    """Key moment start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Short title for the key moment."""

    audible_narrative: Optional[str] = None
    """Summary of what is said during the moment."""

    notable_audible_concepts: Optional[List[str]] = None
    """Evidence-grounded concepts from the audible content."""

    notable_visual_concepts: Optional[List[OutputsKeyMomentNotableVisualConcept]] = None
    """Scored concepts from the visual content."""

    quotable_segment: Optional[OutputsKeyMomentQuotableSegment] = None
    """Best short verbatim quote from the moment when one is supported."""

    visual_narrative: Optional[str] = None
    """Summary of what visually happens during the moment."""


class OutputsSceneCue(BaseModel):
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


class OutputsSceneNotableVisualConcept(BaseModel):
    concept: str
    """Evidence-grounded visual concept containing 2-5 words."""

    rationale: str
    """Brief explanation of the relevance score."""

    score: float
    """Relevance score from 0.0 to 1.0."""


class OutputsSceneShot(BaseModel):
    end_time: float
    """Shot or beat end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Shot or beat start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    visual_description: str
    """Short description of what happens during this shot or beat."""


class OutputsScene(BaseModel):
    cues: List[OutputsSceneCue]
    """Transcript cues overlapping this scene.

    Empty when no usable transcript evidence is available.
    """

    end_time: float
    """Scene end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    shot_count: int
    """Number of source shots or visual beats grouped into the scene."""

    start_time: float
    """Scene start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Short human-readable title for the scene."""

    audible_narrative: Optional[str] = None
    """
    Summary of what is said during the scene, when transcript evidence supports one.
    """

    blended_narrative: Optional[str] = None
    """
    Combined audible and visual takeaway when both evidence types are meaningfully
    present.
    """

    notable_audible_concepts: Optional[List[str]] = None
    """Evidence-grounded concepts from the audible content."""

    notable_visual_concepts: Optional[List[OutputsSceneNotableVisualConcept]] = None
    """Scored concepts from the visual content."""

    shots: Optional[List[OutputsSceneShot]] = None
    """Optional ordered shot or beat breakdown within the scene."""

    visual_narrative: Optional[str] = None
    """Summary of what visually happens during the scene."""


class OutputsAssetUpdatesChapters(BaseModel):
    """Present when a chapters update was attempted.

    Omitted when no chapters were generated; any existing chapters track is left unchanged. When status is `failed` and replaced_track_ids is nonempty, deletion succeeded but replacement creation failed, leaving the asset without a chapters track.
    """

    status: Literal["created", "failed"]
    """Outcome of the requested chapters track update."""

    replaced_track_ids: Optional[List[str]] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    track_id: Optional[str] = None
    """ID of the newly created chapters track."""


class OutputsAssetUpdatesTitle(BaseModel):
    """Present when a title update was requested."""

    status: Literal["updated", "failed"]
    """Outcome of the requested asset title update."""


class OutputsAssetUpdates(BaseModel):
    """Best-effort outcomes for attempted asset updates.

    Omitted when no update was attempted, including when only chapters were requested but none were generated.
    """

    chapters: Optional[OutputsAssetUpdatesChapters] = None
    """Present when a chapters update was attempted.

    Omitted when no chapters were generated; any existing chapters track is left
    unchanged. When status is `failed` and replaced_track_ids is nonempty, deletion
    succeeded but replacement creation failed, leaving the asset without a chapters
    track.
    """

    title: Optional[OutputsAssetUpdatesTitle] = None
    """Present when a title update was requested."""


class Outputs(BaseModel):
    """Workflow results. Present when status is 'completed'."""

    chapters: List[OutputsChapter]
    """Generated chapters in timeline order.

    Chapters are generated only when the analyzed range is at least 60 seconds long
    and has at least two coverage segments. Always present, and may be empty even
    when those conditions are met.
    """

    key_moments: List[OutputsKeyMoment]
    """Generated key moments in timeline order.

    Always present and empty when no moment qualifies.
    """

    scenes: List[OutputsScene]
    """Generated scenes in timeline order.

    Always present and empty for audio-only media.
    """

    summary: str
    """Generated summary of the analyzed media."""

    tags: List[str]
    """Generated tags. Always present and empty when no tag qualifies."""

    title: str
    """Generated title for the analyzed media."""

    asset_updates: Optional[OutputsAssetUpdates] = None
    """Best-effort outcomes for attempted asset updates.

    Omitted when no update was attempted, including when only chapters were
    requested but none were generated.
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


class WebhookAnalyzeStructureJob(BaseModel):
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

    workflow: Literal["analyze-structure"]

    directive: Optional[Directive] = None
    """The directive run that dispatched this job.

    Absent for jobs created via direct API POST.
    """

    errors: Optional[List[Error]] = None
    """Error details. Present when status is 'errored'."""

    outputs: Optional[Outputs] = None
    """Workflow results. Present when status is 'completed'."""

    passthrough: Optional[str] = None
    """Arbitrary string supplied at creation, returned as-is."""

    resources: Optional[Resources] = None
    """Related Mux resources linked to this job."""
