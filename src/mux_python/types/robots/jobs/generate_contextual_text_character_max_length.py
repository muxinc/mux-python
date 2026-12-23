# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["GenerateContextualTextCharacterMaxLength"]


class GenerateContextualTextCharacterMaxLength(BaseModel):
    unit: Literal["characters"]

    value: int
