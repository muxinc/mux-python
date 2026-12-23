# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "WebhookTranslateCaptionsJob",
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
    """The Mux asset ID of the video whose captions will be translated."""

    output_language_code: str
    """BCP 47 language code for the translated output (e.g.

    "es", "ja"). Unless replace_existing_tracks allows replacement, the asset must
    not already have a text track for this language.
    """

    track_id: str
    """Mux text track ID of the source captions.

    Must identify a ready subtitle track, or the single ready legacy text transcript
    without subtitle metadata on an audio-only asset. A missing or unready source is
    rejected.
    """

    never_translate: Optional[List[str]] = None
    """
    Best-effort list of terms (brand names, proper nouns) to preserve verbatim in
    the translated captions. Does not guarantee exact output. Terms must not contain
    '<' or '>', invisible characters, or characters altered by Unicode
    normalization.
    """

    replace_existing_tracks: Optional[Literal["fail", "replace_all", "replace_generated"]] = None
    """
    What to do when the asset already has a text track in the same language as, or
    with the same name as, the translated track. Defaults to `fail`, which rejects
    the request before any translation is billed. `replace_all` deletes every such
    track first. `replace_generated` deletes only Mux Video auto-generated tracks
    and rejects if an uploaded track is in the way. Any value other than `fail`
    requires `upload_to_mux` to be true. Existing tracks are matched by language
    ignoring region subtags, and by name ignoring case, in any status.
    """

    track_name: Optional[str] = None
    """Name for the translated Mux text track.

    Defaults to "{Language} (Auto-translated)", e.g. "Spanish (Auto-translated)".
    Mux requires text track names to be unique on an asset, and an existing track
    with this name is handled according to `replace_existing_tracks`.
    """

    upload_to_mux: Optional[bool] = None
    """
    Whether to upload the translated VTT and attach it as a text track on the Mux
    asset. Defaults to true.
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

    never_translate_terms_preserved: Optional[bool] = None
    """Present when never_translate terms were supplied.

    False when at least one term was not preserved verbatim in the translated
    captions. Preservation is best-effort: verified, not guaranteed.
    """

    replaced_track_ids: Optional[List[str]] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    temporary_vtt_url: Optional[str] = None
    """
    Temporary pre-signed URL to download the translated VTT file, including when
    upload_to_mux is false. Expires 7 days after the job completes.
    """

    track_id: Optional[str] = None
    """
    Mux text track ID of the newly created translated captions, distinct from the
    source parameters.track_id. Present when upload_to_mux is true.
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


class WebhookTranslateCaptionsJob(BaseModel):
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

    workflow: Literal["translate-captions"]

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
