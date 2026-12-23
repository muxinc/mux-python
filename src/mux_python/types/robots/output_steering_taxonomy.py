# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .output_steering_taxonomy_value import OutputSteeringTaxonomyValue

__all__ = ["OutputSteeringTaxonomy"]


class OutputSteeringTaxonomy(BaseModel):
    """
    Controlled vocabulary used as best-effort guidance for generated labels and concepts.
    """

    allow_other: bool
    """When false, the model should prefer values from the taxonomy.

    When true, non-taxonomy values may be used when no taxonomy value applies.
    """

    values: List[OutputSteeringTaxonomyValue]
    """Controlled vocabulary values used as best-effort model guidance."""

    name: Optional[str] = None
    """Optional customer-facing name for the taxonomy."""
