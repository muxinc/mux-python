# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["LiveStreamMetadata"]


class LiveStreamMetadata(BaseModel):
    """Customer provided metadata about this live stream.

    Note: This metadata may be publicly available via the video player. Do not include PII or sensitive information.
    """

    title: Optional[str] = None
    """The live stream title. Max 512 code points."""
