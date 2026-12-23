# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .storyboard_tile import StoryboardTile

__all__ = ["StoryboardMetadata"]


class StoryboardMetadata(BaseModel):
    """
    Metadata describing a [storyboard image](https://docs.mux.com/guides/create-timeline-hover-previews#json), including where each thumbnail tile sits within it and the time it represents.
    """

    duration: float
    """The duration of the asset in seconds."""

    tile_height: int
    """The height of each tile in pixels."""

    tile_width: int
    """The width of each tile in pixels."""

    tiles: List[StoryboardTile]
    """The tiles that make up the storyboard, ordered by start time."""

    url: str
    """
    The URL of the storyboard image, in the format requested with the `format` query
    parameter.
    """
