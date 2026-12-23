# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .find_key_moments_job_parameters_param import FindKeyMomentsJobParametersParam

__all__ = ["FindKeyMomentCreateParams"]


class FindKeyMomentCreateParams(TypedDict, total=False):
    parameters: Required[FindKeyMomentsJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
