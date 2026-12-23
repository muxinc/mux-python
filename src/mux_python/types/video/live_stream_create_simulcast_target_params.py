# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["LiveStreamCreateSimulcastTargetParams"]


class LiveStreamCreateSimulcastTargetParams(TypedDict, total=False):
    url: Required[str]
    """The RTMP(s) or SRT endpoint for a simulcast destination.

    - For RTMP(s) destinations, this should include the application name for the
      third party live streaming service, for example:
      `rtmp://live.example.com/app`.
    - For SRT destinations, this should be a fully formed SRT connection string, for
      example:
      `srt://srt-live.example.com:1234?streamid={stream_key}&passphrase={srt_passphrase}`.

    Note: SRT simulcast targets can only be used when an source is connected over
    SRT.
    """

    passthrough: str
    """Arbitrary user-supplied metadata set by you when creating a simulcast target."""

    stream_key: str
    """
    Stream Key represents a stream identifier on the third party live streaming
    service to send the parent live stream to. Only used for RTMP(s) simulcast
    destinations.
    """
