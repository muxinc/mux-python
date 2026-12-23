# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["AssetGeneratedSubtitleSettings"]


class AssetGeneratedSubtitleSettings(BaseModel):
    language_code: Optional[
        Literal[
            "en",
            "es",
            "it",
            "pt",
            "de",
            "fr",
            "pl",
            "ru",
            "nl",
            "ca",
            "tr",
            "sv",
            "uk",
            "no",
            "fi",
            "sk",
            "el",
            "cs",
            "hr",
            "da",
            "ro",
            "bg",
            "auto",
        ]
    ] = None
    """The language of the audio from which subtitles are generated.

    Selecting a language of "auto" will allow language detection to set the language
    code automatically.
    """

    name: Optional[str] = None
    """A name for this subtitle track."""

    passthrough: Optional[str] = None
    """Arbitrary metadata set for the subtitle track. Max 255 characters."""
