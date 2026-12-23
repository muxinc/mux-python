# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["OutputSteeringTaxonomyValue"]


class OutputSteeringTaxonomyValue(BaseModel):
    label: str
    """Canonical taxonomy value to prefer when supported by the source content."""

    aliases: Optional[List[str]] = None
    """Accepted alternate names that should normalize to the canonical label."""

    description: Optional[str] = None
    """Short explanation of when this value applies."""
