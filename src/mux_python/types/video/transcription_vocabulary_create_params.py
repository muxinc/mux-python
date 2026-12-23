# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["TranscriptionVocabularyCreateParams"]


class TranscriptionVocabularyCreateParams(TypedDict, total=False):
    phrases: Required[SequenceNotStr[str]]
    """
    Phrases, individual words, or proper names to include in the Transcription
    Vocabulary. When the Transcription Vocabulary is attached to a live stream's
    `generated_subtitles`, the probability of successful speech recognition for
    these words or phrases is boosted.
    """

    name: str
    """The user-supplied name of the Transcription Vocabulary."""

    passthrough: str
    """Arbitrary user-supplied metadata set for the Transcription Vocabulary.

    Max 255 characters.
    """
