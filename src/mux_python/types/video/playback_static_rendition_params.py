# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["PlaybackStaticRenditionParams"]


class PlaybackStaticRenditionParams(TypedDict, total=False):
    token: str
    """
    Signed token (JWT) for
    [secure video playback](https://docs.mux.com/guides/secure-video-playback).
    """
