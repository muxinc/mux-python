# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["LiveStreamGeneratedSubtitleSettings"]


class LiveStreamGeneratedSubtitleSettings(BaseModel):
    language_code: Literal["en", "en-US", "es", "fr", "de", "pt", "it"]
    """The language of the audio from which subtitles are generated."""

    name: str
    """A name for this live stream subtitle track."""

    passthrough: Optional[str] = None
    """Arbitrary metadata set for the live stream subtitle track. Max 255 characters."""

    transcription_vocabulary_ids: Optional[List[str]] = None
    """
    Unique identifiers for existing Transcription Vocabularies to use while
    generating subtitles for the live stream. If the Transcription Vocabularies
    provided collectively have more than 1000 phrases, only the first 1000 phrases
    will be included.
    """
