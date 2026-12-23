# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAliasType

from .directive_number_predicate_param import DirectiveNumberPredicateParam
from .directive_string_predicate_param import DirectiveStringPredicateParam

__all__ = ["DirectiveConditionParam"]

DirectiveConditionParam = TypeAliasType(
    "DirectiveConditionParam",
    Union[
        DirectiveNumberPredicateParam,
        DirectiveStringPredicateParam,
        "DirectiveConditionAndParam",
        "DirectiveConditionOrParam",
    ],
)

from .directive_condition_or_param import DirectiveConditionOrParam
from .directive_condition_and_param import DirectiveConditionAndParam
