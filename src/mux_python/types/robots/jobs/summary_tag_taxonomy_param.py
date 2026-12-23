# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["SummaryTagTaxonomyParam", "Value"]


class Value(TypedDict, total=False):
    label: Required[str]
    """Canonical tag value to prefer in generated tags, up to 100 characters."""

    aliases: SequenceNotStr[str]
    """Accepted alternate names that should normalize to the canonical label.

    Up to 10 aliases, each up to 100 characters.
    """

    description: str
    """Short explanation of when this tag applies, up to 300 characters."""


class SummaryTagTaxonomyParam(TypedDict, total=False):
    """Controlled vocabulary for tag generation.

    This steers tags and may be deterministically filtered after generation. Supports up to 50 values and 2000 serialized characters.
    """

    allow_other: Required[bool]
    """When false, generated tags are filtered to taxonomy labels and aliases.

    When true, unmatched tags may remain.
    """

    values: Required[Iterable[Value]]
    """Controlled vocabulary values for generated tags. Supports 1-50 values."""

    name: str
    """Optional customer-facing name for the taxonomy, up to 100 characters."""
