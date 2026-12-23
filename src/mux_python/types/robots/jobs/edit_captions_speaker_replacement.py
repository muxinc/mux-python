# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ...._models import BaseModel

__all__ = ["EditCaptionsSpeakerReplacement"]


class EditCaptionsSpeakerReplacement(BaseModel):
    find: str
    """Existing speaker label without the surrounding square brackets.

    Must match the label in the track exactly, including case.
    """

    replace: str
    """New speaker label without the surrounding square brackets."""
