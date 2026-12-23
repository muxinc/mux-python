# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["TranscriptionVocabulary"]


class TranscriptionVocabulary(BaseModel):
    id: str
    """Unique identifier for the Transcription Vocabulary"""

    created_at: str
    """
    Time the Transcription Vocabulary was created, defined as a Unix timestamp
    (seconds since epoch).
    """

    updated_at: str
    """
    Time the Transcription Vocabulary was updated, defined as a Unix timestamp
    (seconds since epoch).
    """

    name: Optional[str] = None
    """The user-supplied name of the Transcription Vocabulary."""

    passthrough: Optional[str] = None
    """Arbitrary user-supplied metadata set for the Transcription Vocabulary.

    Max 255 characters.
    """

    phrases: Optional[List[str]] = None
    """
    Phrases, individual words, or proper names to include in the Transcription
    Vocabulary. When the Transcription Vocabulary is attached to a live stream's
    `generated_subtitles` configuration, the probability of successful speech
    recognition for these words or phrases is boosted.
    """
