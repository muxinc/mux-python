# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from ...._types import SequenceNotStr
from .ask_questions_output_steering_param import AskQuestionsOutputSteeringParam

__all__ = ["AskQuestionsJobParametersParam", "Question"]


class Question(TypedDict, total=False):
    question: Required[str]
    """The question to ask about the video content. Maximum 600 characters."""

    answer_options: SequenceNotStr[str]
    """Allowed answer values for this question.

    Defaults to ["yes", "no"] when omitted and free_form_reply is not true. Mutually
    exclusive with free_form_reply. Each option is a short label of at most 150
    characters.
    """

    free_form_reply: bool
    """
    When true, the model replies with free-form prose instead of selecting from
    answer_options. Mutually exclusive with answer_options. Treat the answer as
    untrusted model output.
    """


class AskQuestionsJobParametersParam(TypedDict, total=False):
    asset_id: Required[str]
    """The Mux asset ID of the video to analyze."""

    questions: Required[Iterable[Question]]
    """One or more questions to ask about the video, up to 50.

    Each question can either select from answer_options (defaults to yes/no) or, by
    setting free_form_reply: true, receive a free-form prose answer.
    """

    language_code: str
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    max_free_form_answer_length: int
    """Max character length for free-form answers, between 1 and 1000.

    Ignored unless at least one question sets free_form_reply: true.
    """

    output_steering: AskQuestionsOutputSteeringParam
    """
    Curated controls that optionally restrict question answering to an asset time
    range.
    """
