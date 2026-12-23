# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["SummaryTagTaxonomy", "Value"]


class Value(BaseModel):
    label: str
    """Canonical tag value to prefer in generated tags, up to 100 characters."""

    aliases: Optional[List[str]] = None
    """Accepted alternate names that should normalize to the canonical label.

    Up to 10 aliases, each up to 100 characters.
    """

    description: Optional[str] = None
    """Short explanation of when this tag applies, up to 300 characters."""


class SummaryTagTaxonomy(BaseModel):
    """Controlled vocabulary for tag generation.

    This steers tags and may be deterministically filtered after generation. Supports up to 50 values and 2000 serialized characters.
    """

    allow_other: bool
    """When false, generated tags are filtered to taxonomy labels and aliases.

    When true, unmatched tags may remain.
    """

    values: List[Value]
    """Controlled vocabulary values for generated tags. Supports 1-50 values."""

    name: Optional[str] = None
    """Optional customer-facing name for the taxonomy, up to 100 characters."""
