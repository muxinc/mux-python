# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .playback_restriction import PlaybackRestriction

__all__ = ["PlaybackRestrictionResponse"]


class PlaybackRestrictionResponse(BaseModel):
    data: PlaybackRestriction
