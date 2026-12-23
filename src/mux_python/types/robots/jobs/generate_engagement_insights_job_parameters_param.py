# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["GenerateEngagementInsightsJobParametersParam"]


class GenerateEngagementInsightsJobParametersParam(TypedDict, total=False):
    asset_id: Required[str]
    """The Mux asset ID of the video to analyze engagement for."""
