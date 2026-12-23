# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["StoryboardTile"]


class StoryboardTile(BaseModel):
    start: float
    """The time in seconds within the asset that this tile represents."""

    x: int
    """The horizontal offset of the tile within the storyboard image, in pixels."""

    y: int
    """The vertical offset of the tile within the storyboard image, in pixels."""
