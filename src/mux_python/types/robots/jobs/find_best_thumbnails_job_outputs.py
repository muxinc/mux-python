# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = [
    "FindBestThumbnailsJobOutputs",
    "BestThumbnail",
    "BestThumbnailSubscores",
    "AssetUpdates",
    "AssetUpdatesThumbnail",
]


class BestThumbnailSubscores(BaseModel):
    """Per-category quality scores."""

    brand_fit: float
    """Alignment with brand guidelines score (0-1)."""

    composition: float
    """Visual composition and framing quality score (0-1)."""

    contrast_color: float
    """Color contrast and vibrancy score (0-1)."""

    face_or_action: float
    """Presence of faces or dynamic action score (0-1)."""

    focus: float
    """Sharpness and focus quality score (0-1)."""


class BestThumbnail(BaseModel):
    description: str
    """AI-generated description of the frame content."""

    overall: float
    """Overall quality score from 0 to 1."""

    subscores: BestThumbnailSubscores
    """Per-category quality scores."""

    time: float
    """Absolute frame timestamp in seconds on the original asset timeline.

    Fractional seconds are supported.
    """

    alt_text: Optional[str] = None
    """
    Suggested alternative text for the candidate thumbnail image, suitable for use
    with the thumbnail URL in an accessible UI.
    """


class AssetUpdatesThumbnail(BaseModel):
    status: Literal["updated", "failed"]
    """Outcome of the requested asset thumbnail update."""


class AssetUpdates(BaseModel):
    """Recorded asset thumbnail update outcome.

    Omitted when no outcome was recorded, including historical jobs.
    """

    thumbnail: Optional[AssetUpdatesThumbnail] = None


class FindBestThumbnailsJobOutputs(BaseModel):
    """Workflow results. Present when status is completed."""

    best_thumbnails: List[BestThumbnail]
    """Selected thumbnails, ordered best to worst by overall quality score."""

    asset_updates: Optional[AssetUpdates] = None
    """Recorded asset thumbnail update outcome.

    Omitted when no outcome was recorded, including historical jobs.
    """
