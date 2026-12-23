# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ...._models import BaseModel

__all__ = ["GenerateEngagementInsightsJobOutputs", "MomentInsight", "OverallInsight"]


class MomentInsight(BaseModel):
    end_time: float
    """Engagement insight end time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    engagement_score: float
    """Normalized engagement score (0-1)."""

    insight: str
    """Primary insight explaining the engagement pattern."""

    start_time: float
    """Engagement insight start time in seconds on the original asset timeline.

    Fractional seconds are supported.
    """


class OverallInsight(BaseModel):
    """Overall engagement analysis across the video."""

    summary: str
    """Summary of overall engagement patterns."""

    trends: List[str]
    """Key trends identified across the video."""


class GenerateEngagementInsightsJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    moment_insights: List[MomentInsight]
    """Per-moment engagement insights for identified hotspots."""

    overall_insight: OverallInsight
    """Overall engagement analysis across the video."""
