# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .asset import Asset
from ..._models import BaseModel

__all__ = ["AssetResponse"]


class AssetResponse(BaseModel):
    data: Asset
