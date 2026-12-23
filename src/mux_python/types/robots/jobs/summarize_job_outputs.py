# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["SummarizeJobOutputs", "AssetUpdates", "AssetUpdatesTitle"]


class AssetUpdatesTitle(BaseModel):
    status: Literal["updated", "failed"]
    """Outcome of the requested asset title update."""


class AssetUpdates(BaseModel):
    """Recorded asset title update outcome.

    Omitted when no outcome was recorded, including historical jobs.
    """

    title: Optional[AssetUpdatesTitle] = None


class SummarizeJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    description: str
    """Generated description of the video content (typically 2-4 sentences)."""

    tags: List[str]
    """Generated keyword tags for the video."""

    title: str
    """Generated title capturing the essence of the video."""

    asset_updates: Optional[AssetUpdates] = None
    """Recorded asset title update outcome.

    Omitted when no outcome was recorded, including historical jobs.
    """
