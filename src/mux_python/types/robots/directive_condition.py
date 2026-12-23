# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union
from typing_extensions import TypeAlias, TypeAliasType

from ..._compat import PYDANTIC_V1
from .directive_number_predicate import DirectiveNumberPredicate
from .directive_string_predicate import DirectiveStringPredicate

__all__ = ["DirectiveCondition"]

if TYPE_CHECKING or not PYDANTIC_V1:
    DirectiveCondition = TypeAliasType(
        "DirectiveCondition",
        Union[DirectiveNumberPredicate, DirectiveStringPredicate, "DirectiveConditionAnd", "DirectiveConditionOr"],
    )
else:
    DirectiveCondition: TypeAlias = Union[
        DirectiveNumberPredicate, DirectiveStringPredicate, "DirectiveConditionAnd", "DirectiveConditionOr"
    ]

from .directive_condition_or import DirectiveConditionOr
from .directive_condition_and import DirectiveConditionAnd
