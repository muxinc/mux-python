# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["CreateStaticRenditionRequest"]


class CreateStaticRenditionRequest(BaseModel):
    resolution: Literal["highest", "audio-only", "2160p", "1440p", "1080p", "720p", "540p", "480p", "360p", "270p"]

    passthrough: Optional[str] = None
    """Arbitrary user-supplied metadata set for the static rendition.

    Max 255 characters.
    """
