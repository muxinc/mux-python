# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ...._models import BaseModel

__all__ = ["GenerateContextualTextJobOutputs", "Variant", "VariantArtifact"]


class VariantArtifact(BaseModel):
    content: str
    """Generated text for this artifact."""

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """


class Variant(BaseModel):
    artifacts: List[VariantArtifact]
    """Generated deliverables for this variant, one per requested artifact."""

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """


class GenerateContextualTextJobOutputs(BaseModel):
    """Workflow results. Present when status is 'completed'."""

    variants: List[Variant]
    """Generated versions of the complete artifact set, one per requested variant."""
