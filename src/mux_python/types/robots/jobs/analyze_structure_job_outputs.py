# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ..replaced_track_ids import ReplacedTrackIDs

__all__ = [
    "AnalyzeStructureJobOutputs",
    "Chapter",
    "KeyMoment",
    "KeyMomentCue",
    "KeyMomentNotableVisualConcept",
    "KeyMomentQuotableSegment",
    "Scene",
    "SceneCue",
    "SceneNotableVisualConcept",
    "SceneShot",
    "AssetUpdates",
    "AssetUpdatesChapters",
    "AssetUpdatesTitle",
]


class Chapter(BaseModel):
    end_time: float
    """Chapter end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Chapter start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Concise chapter title."""


class KeyMomentCue(BaseModel):
    end_time: float
    """Cue end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Cue start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    text: str
    """Transcript text for this cue."""


class KeyMomentNotableVisualConcept(BaseModel):
    concept: str
    """Evidence-grounded visual concept containing 2-5 words."""

    rationale: str
    """Brief explanation of the relevance score."""

    score: float
    """Relevance score from 0.0 to 1.0."""


class KeyMomentQuotableSegment(BaseModel):
    """Best short verbatim quote from the moment when one is supported."""

    text: str
    """Verbatim transcript quote selected from the key moment."""

    time: float
    """Quote start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """


class KeyMoment(BaseModel):
    cues: List[KeyMomentCue]
    """Transcript cues overlapping this key moment.

    Empty when no usable transcript evidence is available.
    """

    end_time: float
    """Key moment end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    overall_score: float
    """Overall evidence-grounded quality score from 0.0 to 1.0."""

    start_time: float
    """Key moment start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Short title for the key moment."""

    audible_narrative: Optional[str] = None
    """Summary of what is said during the moment."""

    notable_audible_concepts: Optional[List[str]] = None
    """Evidence-grounded concepts from the audible content."""

    notable_visual_concepts: Optional[List[KeyMomentNotableVisualConcept]] = None
    """Scored concepts from the visual content."""

    quotable_segment: Optional[KeyMomentQuotableSegment] = None
    """Best short verbatim quote from the moment when one is supported."""

    visual_narrative: Optional[str] = None
    """Summary of what visually happens during the moment."""


class SceneCue(BaseModel):
    end_time: float
    """Cue end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Cue start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    text: str
    """Transcript text for this cue."""


class SceneNotableVisualConcept(BaseModel):
    concept: str
    """Evidence-grounded visual concept containing 2-5 words."""

    rationale: str
    """Brief explanation of the relevance score."""

    score: float
    """Relevance score from 0.0 to 1.0."""


class SceneShot(BaseModel):
    end_time: float
    """Shot or beat end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    start_time: float
    """Shot or beat start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    visual_description: str
    """Short description of what happens during this shot or beat."""


class Scene(BaseModel):
    cues: List[SceneCue]
    """Transcript cues overlapping this scene.

    Empty when no usable transcript evidence is available.
    """

    end_time: float
    """Scene end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    shot_count: int
    """Number of source shots or visual beats grouped into the scene."""

    start_time: float
    """Scene start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Short human-readable title for the scene."""

    audible_narrative: Optional[str] = None
    """
    Summary of what is said during the scene, when transcript evidence supports one.
    """

    blended_narrative: Optional[str] = None
    """
    Combined audible and visual takeaway when both evidence types are meaningfully
    present.
    """

    notable_audible_concepts: Optional[List[str]] = None
    """Evidence-grounded concepts from the audible content."""

    notable_visual_concepts: Optional[List[SceneNotableVisualConcept]] = None
    """Scored concepts from the visual content."""

    shots: Optional[List[SceneShot]] = None
    """Optional ordered shot or beat breakdown within the scene."""

    visual_narrative: Optional[str] = None
    """Summary of what visually happens during the scene."""


class AssetUpdatesChapters(BaseModel):
    """Present when a chapters update was attempted.

    Omitted when no chapters were generated; any existing chapters track is left unchanged. When status is `failed` and replaced_track_ids is nonempty, deletion succeeded but replacement creation failed, leaving the asset without a chapters track.
    """

    status: Literal["created", "failed"]
    """Outcome of the requested chapters track update."""

    replaced_track_ids: Optional[ReplacedTrackIDs] = None
    """IDs of tracks deleted during replacement.

    Omitted when no deletions were recorded; historical jobs may lack this
    information.
    """

    track_id: Optional[str] = None
    """ID of the newly created chapters track."""


class AssetUpdatesTitle(BaseModel):
    """Present when a title update was requested."""

    status: Literal["updated", "failed"]
    """Outcome of the requested asset title update."""


class AssetUpdates(BaseModel):
    """Best-effort outcomes for attempted asset updates.

    Omitted when no update was attempted, including when only chapters were requested but none were generated.
    """

    chapters: Optional[AssetUpdatesChapters] = None
    """Present when a chapters update was attempted.

    Omitted when no chapters were generated; any existing chapters track is left
    unchanged. When status is `failed` and replaced_track_ids is nonempty, deletion
    succeeded but replacement creation failed, leaving the asset without a chapters
    track.
    """

    title: Optional[AssetUpdatesTitle] = None
    """Present when a title update was requested."""


class AnalyzeStructureJobOutputs(BaseModel):
    """Workflow results. Present when status is 'completed'."""

    chapters: List[Chapter]
    """Generated chapters in timeline order.

    Chapters are generated only when the analyzed range is at least 60 seconds long
    and has at least two coverage segments. Always present, and may be empty even
    when those conditions are met.
    """

    key_moments: List[KeyMoment]
    """Generated key moments in timeline order.

    Always present and empty when no moment qualifies.
    """

    scenes: List[Scene]
    """Generated scenes in timeline order.

    Always present and empty for audio-only media.
    """

    summary: str
    """Generated summary of the analyzed media."""

    tags: List[str]
    """Generated tags. Always present and empty when no tag qualifies."""

    title: str
    """Generated title for the analyzed media."""

    asset_updates: Optional[AssetUpdates] = None
    """Best-effort outcomes for attempted asset updates.

    Omitted when no update was attempted, including when only chapters were
    requested but none were generated.
    """
