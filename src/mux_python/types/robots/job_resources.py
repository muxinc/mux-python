# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .slimline_asset import SlimlineAsset

__all__ = ["JobResources"]


class JobResources(BaseModel):
    """Related Mux resources linked to this job."""

    assets: List[SlimlineAsset]
    """Mux assets associated with this job."""
