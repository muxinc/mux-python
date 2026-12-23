# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ..._utils import PropertyInfo
from ..._models import BaseModel

__all__ = [
    "WebhookGenerateContextualTextJob",
    "Parameters",
    "ParametersArtifact",
    "ParametersArtifactMaxLength",
    "ParametersArtifactMaxLengthGenerateContextualTextCharacterMaxLength",
    "ParametersArtifactMaxLengthGenerateContextualTextWordMaxLength",
    "ParametersVariant",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "Directive",
    "Error",
    "Outputs",
    "OutputsVariant",
    "OutputsVariantArtifact",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


class ParametersArtifactMaxLengthGenerateContextualTextCharacterMaxLength(BaseModel):
    unit: Literal["characters"]

    value: int


class ParametersArtifactMaxLengthGenerateContextualTextWordMaxLength(BaseModel):
    unit: Literal["words"]

    value: int


ParametersArtifactMaxLength: TypeAlias = Annotated[
    Union[
        ParametersArtifactMaxLengthGenerateContextualTextCharacterMaxLength,
        ParametersArtifactMaxLengthGenerateContextualTextWordMaxLength,
    ],
    PropertyInfo(discriminator="unit"),
]


class ParametersArtifact(BaseModel):
    """One deliverable, such as a social post, blog post, or newsletter entry.

    Every variant produces each artifact. The channel sets conventions and a default cap, max_length sets the hard cap, and format controls Markdown.
    """

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """

    channel: Optional[Literal["generic", "x", "linkedin", "facebook", "instagram", "tiktok", "youtube"]] = None
    """
    Publishing channel whose conventions guide the result and set its default
    length: 300 words for generic and linkedin, 250 words for facebook and youtube,
    100 words for tiktok, 1,500 characters for instagram, and 280 characters for x.
    generic has no platform conventions; its style follows the length cap, and a
    max_length above 600 words produces article-style writing such as a blog post or
    newsletter entry.
    """

    format: Optional[Literal["plain", "markdown"]] = None
    """Whether the text may use Markdown syntax. plain contains no Markdown."""

    instructions: Optional[str] = None
    """Optional guidance specific to this artifact, such as the deliverable to write.

    Applies in every variant.
    """

    max_length: Optional[ParametersArtifactMaxLength] = None
    """Hard output cap in characters or words.

    Defaults to the channel's cap. Text aims for about 85% of the cap regardless of
    the source's length, so set the length you want rather than relying on the
    default. x is always capped at 280 characters, even with a word cap.
    """


class ParametersVariant(BaseModel):
    """
    A named version of the complete artifact set: every variant produces every artifact, so 2 variants and 2 artifacts produce 4 pieces of text. The key is an identifier only and does not steer generation; use instructions to give the variant an angle.
    """

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """

    instructions: Optional[str] = None
    """
    Optional bounded guidance that gives this variant a deliberate angle, such as a
    voice, audience, or focus (for example, "Playful voice for a Gen Z audience").
    Applies to every artifact in the variant. Omit it to request another independent
    take on the same brief.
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
    """Curated controls that apply to every generated artifact in every variant.

    Scope bounds execution; the other fields are best-effort writing guidance. To vary voice or audience between variants, use variant instructions.
    """

    audience: Optional[str] = None
    """
    The intended reader, used as best-effort guidance for framing, vocabulary, and
    assumed context.
    """

    brand_terms: Optional[List[str]] = None
    """Preferred brand or domain terms to use when supported by the source content.

    The combined length of all terms must be 240 characters or fewer.
    """

    call_to_action: Optional[Literal["none", "soft", "direct"]] = None
    """
    Best-effort guidance for whether and how the text should invite the reader to
    engage further.
    """

    scope: Optional[ParametersOutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """

    voice: Optional[Literal["conversational", "editorial", "playful", "professional"]] = None
    """Best-effort writing voice for every generated artifact in every variant.

    To give variants different voices, describe the voice in each variant's
    instructions instead.
    """


class Parameters(BaseModel):
    artifacts: List[ParametersArtifact]
    """The deliverables to create.

    Every variant produces each artifact. Supports 1-5 artifacts with unique keys.
    """

    asset_id: str
    """The Mux asset ID whose transcript grounds the generated text."""

    variants: List[ParametersVariant]
    """Named versions of the complete artifact set.

    Every variant produces every artifact. Supports 1-5 variants with unique keys.
    """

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

    Defaults to the selected transcript track's language when available.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """Curated controls that apply to every generated artifact in every variant.

    Scope bounds execution; the other fields are best-effort writing guidance. To
    vary voice or audience between variants, use variant instructions.
    """

    use_shots: Optional[bool] = None
    """
    When true for a video asset, generate or reuse Mux shots and attach a bounded
    sample of shot frames as additional visual evidence. Video assets always include
    a storyboard; the transcript remains authoritative. Not supported for audio-only
    assets.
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


class OutputsVariantArtifact(BaseModel):
    content: str
    """Generated text for this artifact."""

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """


class OutputsVariant(BaseModel):
    artifacts: List[OutputsVariantArtifact]
    """Generated deliverables for this variant, one per requested artifact."""

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """


class Outputs(BaseModel):
    """Workflow results. Present when status is 'completed'."""

    variants: List[OutputsVariant]
    """Generated versions of the complete artifact set, one per requested variant."""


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


class WebhookGenerateContextualTextJob(BaseModel):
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

    workflow: Literal["generate-contextual-text"]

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
