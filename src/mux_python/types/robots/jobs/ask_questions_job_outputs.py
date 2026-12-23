# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["AskQuestionsJobOutputs", "Answer"]


class Answer(BaseModel):
    answer: Optional[str] = None
    """For enum questions, constrained to one of the provided answer_options.

    For free-form questions, responds with prose up to max_free_form_answer_length
    characters - treat as untrusted model output. Null when the question was
    skipped.
    """

    confidence: float
    """Confidence score from 0.0 to 1.0.

    Values above 0.9 indicate clear, unambiguous evidence; 0.7-0.9 strong evidence
    with minor ambiguity; 0.5-0.7 moderate evidence; below 0.5 weak or uncertain
    evidence. Always 0 when skipped.
    """

    question: str
    """The original question that was asked."""

    reasoning: str
    """
    Explanation citing specific visual or audio evidence from the video, or why the
    question was skipped.
    """

    skipped: bool
    """Whether the question was skipped due to irrelevance to the video content."""

    timestamp: Optional[float] = None
    """Seconds from the start of the asset to the moment that supports the answer.

    Omitted when the question is skipped or when no single moment supports the
    answer.
    """


class AskQuestionsJobOutputs(BaseModel):
    """Workflow results. Present when status is 'completed'."""

    answers: List[Answer]
    """One answer per question, in the same order as the input questions."""
