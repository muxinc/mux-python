# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Required, TypeAlias, TypedDict

from .directive_binding_param import DirectiveBindingParam
from .directive_subject_param import DirectiveSubjectParam
from .directive_shots_resource_param import DirectiveShotsResourceParam
from .directive_track_resource_param import DirectiveTrackResourceParam

__all__ = ["DirectiveCreateParams", "Automation", "Resource"]


class DirectiveCreateParams(TypedDict, total=False):
    bindings: Required[Iterable[DirectiveBindingParam]]

    name: Required[str]
    """Human-readable directive name."""

    subject: Required[DirectiveSubjectParam]
    """Mux asset lifecycle subject. Live streams are not supported."""

    automation: Automation
    """Optional automation settings for a v1 Directive.

    Omitted settings default to enabled=false and conditions=null. Null conditions
    select all eligible new assets when automation is enabled.
    """

    resources: Iterable[Resource]
    """Resources required by dependent workflow bindings."""


class Automation(TypedDict, total=False):
    """Optional automation settings for a v1 Directive.

    Omitted settings default to enabled=false and conditions=null. Null conditions select all eligible new assets when automation is enabled.
    """

    conditions: Optional["DirectiveConditionParam"]
    """
    One predicate {field, operator, value}, an AND group {and: [...]}, or an OR
    group {or: [...]}. AND requires every child to match; OR requires at least one.
    Groups may nest up to three logical levels and contain at most 25 predicates
    across the complete expression.
    """

    enabled: bool
    """Whether automation is enabled for this Directive."""


Resource: TypeAlias = Union[DirectiveTrackResourceParam, DirectiveShotsResourceParam]

from .directive_condition_param import DirectiveConditionParam
