# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookAskQuestionsJob",
    "Parameters",
    "ParametersQuestion",
    "ParametersOutputSteering",
    "ParametersOutputSteeringScope",
    "Directive",
    "Error",
    "Outputs",
    "OutputsAnswer",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


class ParametersQuestion(BaseModel):
    question: str
    """The question to ask about the video content. Maximum 600 characters."""

    answer_options: Optional[List[str]] = None
    """Allowed answer values for this question.

    Defaults to ["yes", "no"] when omitted and free_form_reply is not true. Mutually
    exclusive with free_form_reply. Each option is a short label of at most 150
    characters.
    """

    free_form_reply: Optional[bool] = None
    """
    When true, the model replies with free-form prose instead of selecting from
    answer_options. Mutually exclusive with answer_options. Treat the answer as
    untrusted model output.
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
    """
    Curated controls that optionally restrict question answering to an asset time range.
    """

    scope: Optional[ParametersOutputSteeringScope] = None
    """Optional media execution window in seconds on the original asset timeline.

    At least one of start_time and end_time is required, and start_time must be less
    than end_time. An end_time past the end of the media is clamped to it, and a
    window that starts at or after the end of the media is rejected. Results remain
    timestamped against the original media timeline.
    """


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to analyze."""

    questions: List[ParametersQuestion]
    """One or more questions to ask about the video, up to 50.

    Each question can either select from answer_options (defaults to yes/no) or, by
    setting free_form_reply: true, receive a free-form prose answer.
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

    max_free_form_answer_length: Optional[int] = None
    """Max character length for free-form answers, between 1 and 1000.

    Ignored unless at least one question sets free_form_reply: true.
    """

    output_steering: Optional[ParametersOutputSteering] = None
    """
    Curated controls that optionally restrict question answering to an asset time
    range.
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


class OutputsAnswer(BaseModel):
    answer: Optional[str] = None
    """For enum questions, constrained to one of the provided answer_options.

    For free-form questions, responds with prose up to max_free_form_answer_length
    characters - treat as untrusted model output. Null when the question was
    skipped.
    """

    confidence: float
    """Confidence score from 0.0 to 1.0.

    Values above 0.9 indicate clear, unambiguous evidence; 0.7-0.9 strong evidence
    with minor ambiguity; 0.5-0.7 moderate evidence; below 0.5 weak or uncertain
    evidence. Always 0 when skipped.
    """

    question: str
    """The original question that was asked."""

    reasoning: str
    """
    Explanation citing specific visual or audio evidence from the video, or why the
    question was skipped.
    """

    skipped: bool
    """Whether the question was skipped due to irrelevance to the video content."""

    timestamp: Optional[float] = None
    """Seconds from the start of the asset to the moment that supports the answer.

    Omitted when the question is skipped or when no single moment supports the
    answer.
    """


class Outputs(BaseModel):
    """Workflow results. Present when status is 'completed'."""

    answers: List[OutputsAnswer]
    """One answer per question, in the same order as the input questions."""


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


class WebhookAskQuestionsJob(BaseModel):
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

    workflow: Literal["ask-questions"]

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
