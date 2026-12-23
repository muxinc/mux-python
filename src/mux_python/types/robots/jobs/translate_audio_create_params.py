# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .translate_audio_job_parameters_param import TranslateAudioJobParametersParam

__all__ = ["TranslateAudioCreateParams"]


class TranslateAudioCreateParams(TypedDict, total=False):
    parameters: Required[TranslateAudioJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
