# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr

__all__ = ["LiveStreamUpdateGeneratedSubtitlesParams", "GeneratedSubtitle"]


class LiveStreamUpdateGeneratedSubtitlesParams(TypedDict, total=False):
    generated_subtitles: Iterable[GeneratedSubtitle]
    """Update automated speech recognition subtitle configuration for a live stream.

    At most one subtitle track is allowed.
    """


class GeneratedSubtitle(TypedDict, total=False):
    language_code: Literal["en", "en-US", "es", "fr", "de", "pt", "it"]
    """The language of the audio from which subtitles are generated."""

    name: str
    """A name for this live stream subtitle track."""

    passthrough: str
    """Arbitrary metadata set for the live stream subtitle track. Max 255 characters."""

    transcription_vocabulary_ids: SequenceNotStr[str]
    """
    Unique identifiers for existing Transcription Vocabularies to use while
    generating subtitles for the live stream. If the Transcription Vocabularies
    provided collectively have more than 1000 phrases, only the first 1000 phrases
    will be included.
    """
