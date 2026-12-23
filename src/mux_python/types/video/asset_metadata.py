# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["AssetMetadata"]


class AssetMetadata(BaseModel):
    """Customer provided metadata about this asset.

    Note: This metadata may be publicly available via the video player. Do not include PII or sensitive information.
    """

    creator_id: Optional[str] = None
    """This is an identifier you provide to keep track of the creator of the asset.

    Max 128 code points.
    """

    external_id: Optional[str] = None
    """This is an identifier you provide to link the asset to your own data.

    Max 128 code points.
    """

    title: Optional[str] = None
    """The asset title. Max 512 code points."""
