# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ..replaced_track_ids import ReplacedTrackIDs

__all__ = ["GenerateChaptersJobOutputs", "Chapter", "AssetUpdates", "AssetUpdatesChapters"]


class Chapter(BaseModel):
    start_time: float
    """Chapter start time in seconds. The first chapter always starts at 0."""

    title: str
    """Concise chapter title."""


class AssetUpdatesChapters(BaseModel):
    """What happened when the generated chapters were written back to the Mux asset.

    Present only when update_asset_chapters was true. When status is `failed` and replaced_track_ids is nonempty, deletion succeeded but replacement creation failed, leaving the asset without a chapters track.
    """

    status: Literal["created", "failed"]
    """Outcome of the chapters track write.

    `created` means the asset now carries these chapters. `failed` means the write
    was attempted and errored; the chapters in this response are still valid and can
    be applied manually.
    """

    replaced_track_ids: Optional[ReplacedTrackIDs] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    track_id: Optional[str] = None
    """Mux text track ID of the chapters track created on the asset.

    Present when status is `created`.
    """


class AssetUpdates(BaseModel):
    """Recorded best-effort chapters track update outcome.

    A failed update does not fail the analysis job. Omitted when no outcome was recorded.
    """

    chapters: Optional[AssetUpdatesChapters] = None
    """What happened when the generated chapters were written back to the Mux asset.

    Present only when update_asset_chapters was true. When status is `failed` and
    replaced_track_ids is nonempty, deletion succeeded but replacement creation
    failed, leaving the asset without a chapters track.
    """


class GenerateChaptersJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    chapters: List[Chapter]
    """Generated chapters, ordered by start time."""

    asset_updates: Optional[AssetUpdates] = None
    """Recorded best-effort chapters track update outcome.

    A failed update does not fail the analysis job. Omitted when no outcome was
    recorded.
    """
