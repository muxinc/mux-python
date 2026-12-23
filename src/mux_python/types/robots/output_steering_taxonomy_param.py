# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .output_steering_taxonomy_value_param import OutputSteeringTaxonomyValueParam

__all__ = ["OutputSteeringTaxonomyParam"]


class OutputSteeringTaxonomyParam(TypedDict, total=False):
    """
    Controlled vocabulary used as best-effort guidance for generated labels and concepts.
    """

    allow_other: Required[bool]
    """When false, the model should prefer values from the taxonomy.

    When true, non-taxonomy values may be used when no taxonomy value applies.
    """

    values: Required[Iterable[OutputSteeringTaxonomyValueParam]]
    """Controlled vocabulary values used as best-effort model guidance."""

    name: str
    """Optional customer-facing name for the taxonomy."""
