# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .generate_contextual_text_job_parameters_param import GenerateContextualTextJobParametersParam

__all__ = ["GenerateContextualTextCreateParams"]


class GenerateContextualTextCreateParams(TypedDict, total=False):
    parameters: Required[GenerateContextualTextJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
