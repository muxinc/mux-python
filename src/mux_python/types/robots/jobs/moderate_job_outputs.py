# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = [
    "ModerateJobOutputs",
    "MaxScores",
    "ThumbnailModeration",
    "ThumbnailScore",
    "TranscriptModeration",
    "TranscriptScore",
    "FlaggedAction",
]


class MaxScores(BaseModel):
    """
    Highest scores across every moderated thumbnail and transcript window for each category.
    """

    sexual: float

    violence: float


class ThumbnailModeration(BaseModel):
    """Outcome of thumbnail moderation."""

    status: Literal["completed", "skipped", "failed"]
    """
    "completed" if at least one thumbnail was moderated, "skipped" if nothing could
    be moderated on this surface (see skip_reason), "failed" if every thumbnail
    errored so this surface contributed no scores.
    """

    skip_message: Optional[str] = None
    """Present only when status is "skipped".

    Human-readable explanation of skip_reason.
    """

    skip_reason: Optional[Literal["no_video_track", "no_video_in_scope"]] = None
    """Present only when status is "skipped".

    Machine-readable reason nothing was moderated.
    """


class ThumbnailScore(BaseModel):
    sexual: float
    """Sexual content score from 0.0 to 1.0."""

    time: float
    """Time in seconds of the thumbnail within the video."""

    violence: float
    """Violence content score from 0.0 to 1.0."""


class TranscriptModeration(BaseModel):
    """Outcome of transcript moderation."""

    status: Literal["completed", "skipped", "failed"]
    """
    "completed" if at least one transcript window was moderated, "skipped" if
    nothing could be moderated on this surface (see skip_reason), "failed" if every
    transcript window errored so this surface contributed no scores.
    """

    skip_message: Optional[str] = None
    """Present only when status is "skipped".

    Human-readable explanation of skip_reason.
    """

    skip_reason: Optional[Literal["no_ready_text_track", "no_cues", "disabled"]] = None
    """Present only when status is "skipped".

    Machine-readable reason nothing was moderated.
    """


class TranscriptScore(BaseModel):
    end_time: float
    """Time in seconds where the moderated transcript window ends."""

    sexual: float
    """Sexual content score from 0.0 to 1.0."""

    start_time: float
    """Time in seconds where the moderated transcript window starts."""

    violence: float
    """Violence content score from 0.0 to 1.0."""


class FlaggedAction(BaseModel):
    """Present only when on_flagged was set and exceeds_threshold was true.

    Records the action taken and which playback IDs were deleted.
    """

    action: Literal["delete_playback_ids"]

    deleted_playback_ids: List[str]
    """
    Playback IDs that were deleted from the asset because it exceeded the threshold.
    """


class ModerateJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    exceeds_threshold: bool
    """True if any category's max score exceeds its configured threshold."""

    max_scores: MaxScores
    """
    Highest scores across every moderated thumbnail and transcript window for each
    category.
    """

    thumbnail_moderation: ThumbnailModeration
    """Outcome of thumbnail moderation."""

    thumbnail_scores: List[ThumbnailScore]
    """Per-thumbnail moderation scores. Empty for audio-only assets."""

    transcript_moderation: TranscriptModeration
    """Outcome of transcript moderation."""

    transcript_scores: List[TranscriptScore]
    """Per-window transcript moderation scores.

    Empty when transcript moderation was skipped.
    """

    flagged_action: Optional[FlaggedAction] = None
    """Present only when on_flagged was set and exceeds_threshold was true.

    Records the action taken and which playback IDs were deleted.
    """
