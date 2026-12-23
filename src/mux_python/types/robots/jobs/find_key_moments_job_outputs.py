# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["FindKeyMomentsJobOutputs", "Moment", "MomentCue", "MomentNotableVisualConcept", "MomentQuotableSegment"]


class MomentCue(BaseModel):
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


class MomentNotableVisualConcept(BaseModel):
    concept: str
    """Multi-word visual concept (2-5 words)."""

    rationale: str
    """Brief explanation of the relevance score."""

    score: float
    """
    Relevance score from 0.0 to 1.0 measuring how important the visual concept is to
    the moment's available evidence.
    """


class MomentQuotableSegment(BaseModel):
    """Best short, verbatim quote from within this moment.

    Omitted when the selected video moment has no source-grounded transcript quote.
    """

    text: str
    """Verbatim transcript quote selected from within the key moment."""

    time: float
    """Quote start timestamp in seconds on the original asset timeline.

    Fractional seconds are supported.
    """


class Moment(BaseModel):
    audible_narrative: str
    """One-sentence summary of what is being said during the moment.

    Empty when no transcript evidence is available.
    """

    cues: List[MomentCue]
    """Contiguous transcript segments that comprise this moment.

    Empty when video selection identifies the moment without transcript evidence.
    """

    end_time: float
    """Key moment end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    notable_audible_concepts: List[str]
    """Multi-word descriptive phrases (2-5 words each) capturing key audible concepts.

    Empty when no transcript evidence is available.
    """

    overall_score: float
    """
    Weighted quality score from 0.0 to 1.0 based on the audible and/or visual
    evidence available to the selected analysis mode.
    """

    start_time: float
    """Key moment start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    title: str
    """Short catchy title for the moment (3-8 words)."""

    notable_visual_concepts: Optional[List[MomentNotableVisualConcept]] = None
    """Scored visual concepts extracted from sampled frames.

    Present for video assets only.
    """

    quotable_segment: Optional[MomentQuotableSegment] = None
    """Best short, verbatim quote from within this moment.

    Omitted when the selected video moment has no source-grounded transcript quote.
    """

    visual_narrative: Optional[str] = None
    """One-sentence summary of what is visually happening.

    Present for video assets only.
    """


class FindKeyMomentsJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    moments: List[Moment]
    """
    Extracted key moments, ordered by their absolute position on the original asset
    timeline.
    """
