# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, TypedDict

__all__ = ["LiveStreamUpdateEmbeddedSubtitlesParams", "EmbeddedSubtitle"]


class LiveStreamUpdateEmbeddedSubtitlesParams(TypedDict, total=False):
    embedded_subtitles: Iterable[EmbeddedSubtitle]
    """Describe the embedded closed caption contents of the incoming live stream."""


class EmbeddedSubtitle(TypedDict, total=False):
    language_channel: Literal["cc1", "cc2", "cc3", "cc4"]
    """CEA-608 caption channel to read data from."""

    language_code: str
    """The language of the closed caption stream. Value must be BCP 47 compliant."""

    name: str
    """A name for this live stream closed caption track."""

    passthrough: str
    """Arbitrary user-supplied metadata set for the live stream closed caption track.

    Max 255 characters.
    """
