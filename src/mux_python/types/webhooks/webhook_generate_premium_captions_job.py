# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookGeneratePremiumCaptionsJob",
    "Parameters",
    "Directive",
    "Error",
    "Outputs",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to caption."""

    include_speakers: Optional[bool] = None
    """When true, speaker labels are identified and added to each caption cue.

    Useful for interviews, podcasts, and multi-speaker content.
    """

    include_words: Optional[bool] = None
    """
    When true, word-level timestamps are exported as a JSON file accessible via
    temporary_words_url in the job outputs. The URL expires 7 days after the job
    completes. Billed at a higher unit rate.
    """

    language_code: Optional[str] = None
    """BCP 47 language code of the audio (e.g.

    "en", "es"). A best-effort hint that biases transcription toward this language —
    it is not verified against the audio and does not guarantee the output language.
    When supplied, language detection is skipped and the captions are labeled with
    this code. The language will be auto-detected when omitted; existing tracks are
    then checked against `replace_existing_tracks` after transcription, so a
    same-language conflict errors the job at track creation instead of being
    rejected up front, and a deleting policy only applies when the detection is
    confident.
    """

    phrases: Optional[List[str]] = None
    """
    Best-effort list of words or short phrases (proper nouns, product names, jargon)
    likely to appear in the audio, used to bias recognition toward correct
    spellings. Does not guarantee exact output. Each phrase may contain at most 49
    characters and 5 words, and must not contain the characters <, >, {, }, [, ], or
    \\..
    """

    replace_existing_tracks: Optional[Literal["fail", "replace_all", "replace_generated"]] = None
    """
    What to do when the asset already has a text track in the same language as, or
    with the same name as, the new caption track. Defaults to `fail`, which rejects
    the request before any work is billed. `replace_all` deletes every such track
    first. `replace_generated` deletes only Mux Video auto-generated tracks and
    rejects if an uploaded track is in the way. Existing tracks are matched by
    language ignoring region subtags, and by name ignoring case, in any status. When
    `language_code` is omitted the detected language is used, and tracks are only
    deleted when the detection is confident; otherwise the job behaves as `fail`.
    """

    track_name: Optional[str] = None
    """Custom name for the uploaded Mux text track.

    Defaults to "{Language} (Generated)", e.g. "English (Generated)". Mux requires
    text track names to be unique on an asset.
    """

    upload_to_mux: Optional[bool] = None
    """Whether to upload the generated SRT to the Mux asset as a new text track.

    Defaults to true. When false, no track is created and `replace_existing_tracks`
    must be `fail`; the generated SRT remains available via `temporary_srt_url`.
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


class Outputs(BaseModel):
    """Workflow results. Present when status is completed."""

    language_code: str
    """
    Resolved language code of the generated captions (may differ from the requested
    code when auto-detected).
    """

    auto_language_confidence: Optional[float] = None
    """
    The transcription model's confidence in its automatic language detection, from 0
    to 1. Always 1 when language_code was supplied in the request, since detection
    is skipped.
    """

    detected_language_code: Optional[str] = None
    """Language code reported by the transcription model.

    Only a genuine detection when language_code was omitted from the request; when a
    language_code hint was supplied, detection is skipped and this echoes the
    requested language.
    """

    replaced_track_ids: Optional[List[str]] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    temporary_srt_url: Optional[str] = None
    """Temporary pre-signed URL to download the generated SRT file.

    Expires 7 days after the job completes.
    """

    temporary_words_url: Optional[str] = None
    """Temporary pre-signed URL to download the word-level timestamp JSON.

    Present when include_words is true. Expires 7 days after the job completes.
    Download and store this file for long-term access.
    """

    track_id: Optional[str] = None
    """Mux text track ID of the newly uploaded caption track.

    Omitted when upload_to_mux is false.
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


class WebhookGeneratePremiumCaptionsJob(BaseModel):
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

    workflow: Literal["generate-premium-captions"]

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
