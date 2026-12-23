# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Required, TypedDict

__all__ = ["DirectiveNumberPredicateParam"]


class DirectiveNumberPredicateParam(TypedDict, total=False):
    """Compares a numeric asset field.

    Unsupported field and operator combinations are rejected with 422.
    """

    field: Required[str]
    """
    Numeric asset field: duration (seconds, including fractional seconds) or
    max_stored_frame_rate (frames per second).
    """

    operator: Required[str]
    """
    One of equals, not_equals, greater_than, greater_than_or_equal, less_than,
    less_than_or_equal, in, not_in. in and not_in take a list of 1–50 values; every
    other operator takes a single value. Missing or inapplicable asset fields,
    including unknown frame rate, fail every comparison, including not_equals and
    not_in.
    """

    value: Required[Union[float, Iterable[float]]]
    """Finite nonnegative number, or a list of them for in and not_in.

    Values are compared without rounding or unit conversion.
    """
