# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["GenerateContextualTextVariantParam"]


class GenerateContextualTextVariantParam(TypedDict, total=False):
    """
    A named version of the complete artifact set: every variant produces every artifact, so 2 variants and 2 artifacts produce 4 pieces of text. The key is an identifier only and does not steer generation; use instructions to give the variant an angle.
    """

    key: Required[str]
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """

    instructions: str
    """
    Optional bounded guidance that gives this variant a deliberate angle, such as a
    voice, audience, or focus (for example, "Playful voice for a Gen Z audience").
    Applies to every artifact in the variant. Omit it to request another independent
    take on the same brief.
    """
