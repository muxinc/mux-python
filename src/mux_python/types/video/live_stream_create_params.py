# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr
from .asset_options_param import AssetOptionsParam
from ..shared.playback_policy import PlaybackPolicy
from .live_stream_metadata_param import LiveStreamMetadataParam
from ..shared_params.create_playback_id_request import CreatePlaybackIdRequest

__all__ = ["LiveStreamCreateParams", "EmbeddedSubtitle", "GeneratedSubtitle", "SimulcastTarget"]


class LiveStreamCreateParams(TypedDict, total=False):
    advanced_playback_policies: Iterable[CreatePlaybackIdRequest]
    """
    An array of playback policy objects that you want applied on this live stream
    and available through `playback_ids`. `advanced_playback_policies` must be used
    instead of `playback_policies` when creating a DRM playback ID.
    """

    audio_only: bool
    """
    Force the live stream to only process the audio track when the value is set to
    true. Mux drops the video track if broadcasted.
    """

    embedded_subtitles: Iterable[EmbeddedSubtitle]
    """Describe the embedded closed caption contents of the incoming live stream."""

    generated_subtitles: Iterable[GeneratedSubtitle]
    """
    Configure the incoming live stream to include subtitles created with automatic
    speech recognition. Each Asset created from a live stream with
    `generated_subtitles` configured will automatically receive two text tracks. The
    first of these will have a `text_source` value of `generated_live`, and will be
    available with `ready` status as soon as the stream is live. The second text
    track will have a `text_source` value of `generated_live_final` and will contain
    subtitles with improved accuracy, timing, and formatting. However,
    `generated_live_final` tracks will not be available in `ready` status until the
    live stream ends. If an Asset has both `generated_live` and
    `generated_live_final` tracks that are `ready`, then only the
    `generated_live_final` track will be included during playback.
    """

    latency_mode: Literal["low", "reduced", "standard"]
    """
    Latency is the time from when the streamer transmits a frame of video to when
    you see it in the player. Set this as an alternative to setting low latency or
    reduced latency flags.
    """

    low_latency: bool
    """This field is deprecated.

    Please use `latency_mode` instead. Latency is the time from when the streamer
    transmits a frame of video to when you see it in the player. Setting this option
    will enable compatibility with the LL-HLS specification for low-latency
    streaming. This typically has lower latency than Reduced Latency streams, and
    cannot be combined with Reduced Latency.
    """

    max_continuous_duration: int
    """
    The time in seconds a live stream may be continuously active before being
    disconnected. Defaults to 12 hours.
    """

    meta: LiveStreamMetadataParam
    """Customer provided metadata about this live stream.

    Note: This metadata may be publicly available via the video player. Do not
    include PII or sensitive information.
    """

    new_asset_settings: AssetOptionsParam

    passthrough: str

    playback_policies: List[PlaybackPolicy]
    """
    An array of playback policy names that you want applied to this live stream and
    available through `playback_ids`. Options include:

    - `"public"` (anyone with the playback URL can stream the live stream).
    - `"signed"` (an additional access token is required to play the live stream).

    If no `playback_policies` is set, the live stream will have no playback IDs and
    will therefore not be playable. For simplicity, a single string name can be used
    in place of the array in the case of only one playback policy.
    """

    playback_policy: List[PlaybackPolicy]
    """Deprecated. Use `playback_policies` instead, which accepts an identical type."""

    reconnect_slate_url: str
    """
    The URL of the image file that Mux should download and use as slate media during
    interruptions of the live stream media. This file will be downloaded each time a
    new recorded asset is created from the live stream. If this is not set, the
    default slate media will be used.
    """

    reconnect_window: float
    """
    When live streaming software disconnects from Mux, either intentionally or due
    to a drop in the network, the Reconnect Window is the time in seconds that Mux
    should wait for the streaming software to reconnect before considering the live
    stream finished and completing the recorded asset. Defaults to 60 seconds on the
    API if not specified.

    If not specified directly, Standard Latency streams have a Reconnect Window of
    60 seconds; Reduced and Low Latency streams have a default of 0 seconds, or no
    Reconnect Window. For that reason, we suggest specifying a value other than zero
    for Reduced and Low Latency streams.

    Reduced and Low Latency streams with a Reconnect Window greater than zero will
    insert slate media into the recorded asset while waiting for the streaming
    software to reconnect or when there are brief interruptions in the live stream
    media. When using a Reconnect Window setting higher than 60 seconds with a
    Standard Latency stream, we highly recommend enabling slate with the
    `use_slate_for_standard_latency` option.
    """

    reduced_latency: bool
    """This field is deprecated.

    Please use `latency_mode` instead. Latency is the time from when the streamer
    transmits a frame of video to when you see it in the player. Set this if you
    want lower latency for your live stream. Read more here:
    https://mux.com/blog/reduced-latency-for-mux-live-streaming-now-available/
    """

    simulcast_targets: Iterable[SimulcastTarget]

    test: bool
    """Marks the live stream as a test live stream when the value is set to true.

    A test live stream can help evaluate the Mux Video APIs without incurring any
    cost. There is no limit on number of test live streams created. Test live
    streams are watermarked with the Mux logo and limited to 5 minutes. The test
    live stream is disabled after the stream is active for 5 mins and the recorded
    asset also deleted after 24 hours.
    """

    use_slate_for_standard_latency: bool
    """
    By default, Standard Latency live streams do not have slate media inserted while
    waiting for live streaming software to reconnect to Mux. Setting this to true
    enables slate insertion on a Standard Latency stream.
    """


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


class SimulcastTarget(TypedDict, total=False):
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
