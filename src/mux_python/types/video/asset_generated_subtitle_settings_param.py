# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["AssetGeneratedSubtitleSettingsParam"]


class AssetGeneratedSubtitleSettingsParam(TypedDict, total=False):
    language_code: Literal[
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
    """The language of the audio from which subtitles are generated.

    Selecting a language of "auto" will allow language detection to set the language
    code automatically.
    """

    name: str
    """A name for this subtitle track."""

    passthrough: str
    """Arbitrary metadata set for the subtitle track. Max 255 characters."""
