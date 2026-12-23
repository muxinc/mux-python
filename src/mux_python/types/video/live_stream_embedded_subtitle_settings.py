# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["LiveStreamEmbeddedSubtitleSettings"]


class LiveStreamEmbeddedSubtitleSettings(BaseModel):
    language_channel: Literal["cc1", "cc2", "cc3", "cc4"]
    """CEA-608 caption channel to read data from."""

    language_code: str
    """The language of the closed caption stream. Value must be BCP 47 compliant."""

    name: str
    """A name for this live stream closed caption track."""

    passthrough: Optional[str] = None
    """Arbitrary user-supplied metadata set for the live stream closed caption track.

    Max 255 characters.
    """
