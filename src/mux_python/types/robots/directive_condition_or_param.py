# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import TypedDict

__all__ = ["DirectiveConditionOrParam"]

_DirectiveConditionOrParamReservedKeywords = TypedDict(
    "_DirectiveConditionOrParamReservedKeywords",
    {
        "or": Iterable["DirectiveConditionParam"],
    },
    total=False,
)


class DirectiveConditionOrParam(_DirectiveConditionOrParamReservedKeywords, total=False):
    pass


from .directive_condition_param import DirectiveConditionParam
