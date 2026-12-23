# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .translate_captions_job_parameters_param import TranslateCaptionsJobParametersParam

__all__ = ["TranslateCaptionCreateParams"]


class TranslateCaptionCreateParams(TypedDict, total=False):
    parameters: Required[TranslateCaptionsJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
