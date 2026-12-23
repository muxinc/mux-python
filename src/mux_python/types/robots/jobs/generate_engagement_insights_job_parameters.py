# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ...._models import BaseModel

__all__ = ["GenerateEngagementInsightsJobParameters"]


class GenerateEngagementInsightsJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to analyze engagement for."""
