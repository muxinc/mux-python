# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .moderate_job_parameters_param import ModerateJobParametersParam

__all__ = ["ModerateCreateParams"]


class ModerateCreateParams(TypedDict, total=False):
    parameters: Required[ModerateJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
