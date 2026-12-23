# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import TypeAlias, TypedDict

from .directive_number_predicate_param import DirectiveNumberPredicateParam
from .directive_string_predicate_param import DirectiveStringPredicateParam

__all__ = ["DirectiveUpdateParams", "Automation", "AutomationConditions"]


class DirectiveUpdateParams(TypedDict, total=False):
    automation: Automation
    """Partial automation settings.

    Omit enabled or conditions to preserve the corresponding saved value. A supplied
    condition object replaces the entire expression; null clears filtering and
    selects all eligible new assets. Disabling preserves the saved conditions.
    """

    name: str
    """Human-readable directive name."""


AutomationConditions: TypeAlias = Union[
    DirectiveNumberPredicateParam,
    DirectiveStringPredicateParam,
    "DirectiveConditionAndParam",
    "DirectiveConditionOrParam",
]


class Automation(TypedDict, total=False):
    """Partial automation settings.

    Omit enabled or conditions to preserve the corresponding saved value. A supplied condition object replaces the entire expression; null clears filtering and selects all eligible new assets. Disabling preserves the saved conditions.
    """

    conditions: Optional[AutomationConditions]
    """Null selects all eligible new assets.

    Otherwise, supply one predicate {field, operator, value}, an AND group {and:
    [...]}, or an OR group {or: [...]}. AND requires every child to match; OR
    requires at least one. Groups may nest up to three logical levels and contain at
    most 25 predicates across the complete expression. Membership lists contain 1–50
    values. Missing or inapplicable asset fields, including unknown frame rate, fail
    every comparison, including not_equals and not_in.
    """

    enabled: bool
    """Whether automation is enabled for this Directive."""


from .directive_condition_or_param import DirectiveConditionOrParam
from .directive_condition_and_param import DirectiveConditionAndParam
