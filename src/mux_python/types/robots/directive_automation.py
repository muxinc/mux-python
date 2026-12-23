# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel

__all__ = ["DirectiveAutomation"]


class DirectiveAutomation(BaseModel):
    """
    When enabled, automation starts this Directive for eligible new assets when they become ready. Enabling automation does not scan or backfill the existing asset library. Allow up to one minute for automation changes to take effect. Disabling automation preserves its conditions. Runs already started continue and use billable Robots units at the normal workflow rates. Manual starts and explicit asset attachments are independent of these conditions.
    """

    conditions: Optional["DirectiveCondition"] = None
    """
    One predicate {field, operator, value}, an AND group {and: [...]}, or an OR
    group {or: [...]}. AND requires every child to match; OR requires at least one.
    Groups may nest up to three logical levels and contain at most 25 predicates
    across the complete expression.
    """

    enabled: bool
    """Whether automation is enabled for this Directive."""


from .directive_condition import DirectiveCondition
