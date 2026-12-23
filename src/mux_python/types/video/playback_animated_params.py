# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["PlaybackAnimatedParams"]


class PlaybackAnimatedParams(TypedDict, total=False):
    token: str
    """
    Signed token (JWT) for
    [secure video playback](https://docs.mux.com/guides/secure-video-playback).
    """

    end: float
    """The time (in seconds) of the video timeline where the GIF ends.

    Defaults to 5 seconds after the start. Maximum total duration of GIF is limited
    to 10 seconds; minimum total duration of GIF is 250ms.
    """

    fps: int
    """The frame rate of the generated GIF. Defaults to 15 fps. Max 30 fps."""

    height: int
    """The height in pixels of the animated GIF.

    The default height is determined by preserving aspect ratio with the width
    provided. Maximum height is 640px.
    """

    start: float
    """The time (in seconds) of the video timeline where the animated GIF should begin.

    Defaults to 0.
    """

    width: int
    """The width in pixels of the animated GIF.

    Default is 320px, or if height is provided, the width is determined by
    preserving aspect ratio with the height. Max width is 640px.
    """
