# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["OutputSteeringTaxonomyValueParam"]


class OutputSteeringTaxonomyValueParam(TypedDict, total=False):
    label: Required[str]
    """Canonical taxonomy value to prefer when supported by the source content."""

    aliases: SequenceNotStr[str]
    """Accepted alternate names that should normalize to the canonical label."""

    description: str
    """Short explanation of when this value applies."""
