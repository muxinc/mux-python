# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookEditCaptionsJob",
    "Parameters",
    "ParametersAutoCensorProfanity",
    "ParametersReplacement",
    "ParametersSpeakerReplacement",
    "Directive",
    "Error",
    "Outputs",
    "Resources",
    "ResourcesAsset",
    "ResourcesAsset_Links",
    "ResourcesAsset_LinksSelf",
    "ResourcesAssetMeta",
]


class ParametersAutoCensorProfanity(BaseModel):
    """
    Optional LLM-driven profanity detection and censorship rules applied to the selected caption track.
    """

    always_censor: Optional[List[str]] = None
    """
    Additional words or short phrases that should always be censored even if the
    model does not detect them.
    """

    detection_method: Optional[Literal["llm"]] = None
    """How profanity is detected.

    Currently only `llm` is supported, which uses an LLM to identify profanity in
    cue text.
    """

    mode: Optional[Literal["blank", "remove", "mask"]] = None
    """
    Replacement strategy for detected profanity: blank inserts bracketed
    underscores, remove drops the match, and mask replaces characters with question
    marks. Defaults to "blank".
    """

    never_censor: Optional[List[str]] = None
    """
    Words or short phrases that should never be censored even if the model flags
    them.
    """


class ParametersReplacement(BaseModel):
    find: str
    """Exact word or phrase to replace in cue text."""

    replace: str
    """Replacement text to insert when a match is found.

    Use an empty string to delete the match.
    """

    case_sensitive: Optional[bool] = None
    """When true, `find` is matched only with exact case.

    Defaults to false (case-insensitive matching), so "gonna" also matches "Gonna"
    and "GONNA".
    """


class ParametersSpeakerReplacement(BaseModel):
    find: str
    """Existing speaker label without the surrounding square brackets.

    Must match the label in the track exactly, including case.
    """

    replace: str
    """New speaker label without the surrounding square brackets."""


class Parameters(BaseModel):
    asset_id: str
    """The Mux asset ID whose existing text track should be edited."""

    track_id: str
    """Mux text track ID of the source captions.

    Must identify a ready subtitle track, or the single ready legacy text transcript
    without subtitle metadata on an audio-only asset. A missing or unready source is
    rejected.
    """

    auto_censor_profanity: Optional[ParametersAutoCensorProfanity] = None
    """
    Optional LLM-driven profanity detection and censorship rules applied to the
    selected caption track.
    """

    replace_existing_tracks: Optional[Literal["replace", "fail"]] = None
    """What to do with the source track.

    Defaults to `replace`: the source is deleted and the edited track takes its
    place under the same name, language and closed-captions setting; no other track
    is touched, and the source is restored if the edited track can't be added.
    `fail` deletes nothing and adds the edited track alongside the source, so it
    requires a `track_name` different from the source's. Either way the request is
    rejected if a track other than the source already has the edited track's name.
    `replace` requires `upload_to_mux` to be true.
    """

    replacements: Optional[List[ParametersReplacement]] = None
    """Optional static word or phrase replacements applied directly to cue text."""

    speaker_replacements: Optional[List[ParametersSpeakerReplacement]] = None
    """Optional replacements for bracketed speaker labels at the start of caption cues.

    Values omit the surrounding square brackets, and matching spoken text is not
    changed.
    """

    track_name: Optional[str] = None
    """Name for the edited Mux text track.

    Defaults to the source track's name. Required and must differ from the source's
    name when `replace_existing_tracks` is `fail`. Mux requires text track names to
    be unique on an asset.
    """

    upload_to_mux: Optional[bool] = None
    """Whether to upload the edited VTT back to the Mux asset as a text track.

    Defaults to true.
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

    total_replacement_count: int
    """Total count of cue text replacements applied across all edit operations."""

    replaced_track_ids: Optional[List[str]] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    temporary_vtt_url: Optional[str] = None
    """Temporary pre-signed URL for downloading the edited VTT file.

    Expires 7 days after the job completes.
    """

    track_id: Optional[str] = None
    """
    Mux text track ID of the newly created edited captions, distinct from the source
    parameters.track_id. Present when upload_to_mux is true and the upload succeeds.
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


class WebhookEditCaptionsJob(BaseModel):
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

    workflow: Literal["edit-captions"]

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
