# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from ..replaced_track_ids import ReplacedTrackIDs

__all__ = ["TranslateAudioJobOutputs"]


class TranslateAudioJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    caption_track_id: Optional[str] = None
    """Mux subtitle track ID when caption upload succeeded.

    Omitted when caption upload was not requested or failed. Mux has accepted the
    track, which may still be preparing.
    """

    replaced_caption_track_ids: Optional[ReplacedTrackIDs] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    replaced_track_ids: Optional[ReplacedTrackIDs] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    temporary_audio_url: Optional[str] = None
    """
    Temporary pre-signed URL to download the dubbed audio with the FLAC output
    format. Expires 7 days after the job completes.
    """

    temporary_vtt_url: Optional[str] = None
    """
    Temporary download URL for the dub's translated WebVTT, available independently
    of asset uploads when retrieval succeeds. Expires after 7 days. This is the
    dubbing translation, not a separate caption translation.
    """

    track_id: Optional[str] = None
    """Mux audio track ID, present when upload_to_mux is true."""
