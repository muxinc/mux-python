# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["DirectiveConditionOr"]


class DirectiveConditionOr(BaseModel):
    or_: List["DirectiveCondition"] = FieldInfo(alias="or")
    """Matches when at least one child condition matches."""


from .directive_condition import DirectiveCondition
