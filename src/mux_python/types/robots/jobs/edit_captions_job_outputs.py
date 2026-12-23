# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from ..replaced_track_ids import ReplacedTrackIDs

__all__ = ["EditCaptionsJobOutputs"]


class EditCaptionsJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    total_replacement_count: int
    """Total count of cue text replacements applied across all edit operations."""

    replaced_track_ids: Optional[ReplacedTrackIDs] = None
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
