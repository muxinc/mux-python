# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from ..replaced_track_ids import ReplacedTrackIDs

__all__ = ["GeneratePremiumCaptionsJobOutputs"]


class GeneratePremiumCaptionsJobOutputs(BaseModel):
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

    replaced_track_ids: Optional[ReplacedTrackIDs] = None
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
