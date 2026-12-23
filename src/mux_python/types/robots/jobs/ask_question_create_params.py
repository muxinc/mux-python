# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .ask_questions_job_parameters_param import AskQuestionsJobParametersParam

__all__ = ["AskQuestionCreateParams"]


class AskQuestionCreateParams(TypedDict, total=False):
    parameters: Required[AskQuestionsJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
