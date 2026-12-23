# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from ..replaced_track_ids import ReplacedTrackIDs

__all__ = ["TranslateCaptionsJobOutputs"]


class TranslateCaptionsJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    never_translate_terms_preserved: Optional[bool] = None
    """Present when never_translate terms were supplied.

    False when at least one term was not preserved verbatim in the translated
    captions. Preservation is best-effort: verified, not guaranteed.
    """

    replaced_track_ids: Optional[ReplacedTrackIDs] = None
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
