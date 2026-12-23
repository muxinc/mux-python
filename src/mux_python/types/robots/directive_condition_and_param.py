# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import TypedDict

__all__ = ["DirectiveConditionAndParam"]

_DirectiveConditionAndParamReservedKeywords = TypedDict(
    "_DirectiveConditionAndParamReservedKeywords",
    {
        "and": Iterable["DirectiveConditionParam"],
    },
    total=False,
)


class DirectiveConditionAndParam(_DirectiveConditionAndParamReservedKeywords, total=False):
    pass


from .directive_condition_param import DirectiveConditionParam
