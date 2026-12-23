# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Type, Iterable, cast
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import DataWrapper
from ...pagination import SyncBasePage, AsyncBasePage
from ...types.video import (
    live_stream_list_params,
    live_stream_create_params,
    live_stream_update_params,
    live_stream_create_playback_id_params,
    live_stream_create_simulcast_target_params,
    live_stream_update_embedded_subtitles_params,
    live_stream_update_generated_subtitles_params,
    live_stream_update_new_asset_settings_static_renditions_params,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.video.live_stream import LiveStream
from ...types.shared.playback_id import PlaybackId
from ...types.shared.playback_policy import PlaybackPolicy
from ...types.video.simulcast_target import SimulcastTarget
from ...types.video.asset_options_param import AssetOptionsParam
from ...types.video.live_stream_metadata_param import LiveStreamMetadataParam
from ...types.shared_params.create_playback_id_request import CreatePlaybackIdRequest
from ...types.video.create_static_rendition_request_param import CreateStaticRenditionRequestParam

__all__ = ["LiveStreamsResource", "AsyncLiveStreamsResource"]


class LiveStreamsResource(SyncAPIResource):
    """A Live Stream represents a unique live stream of video being pushed to Mux.

    It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

    A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

    Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

    Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
    """

    @cached_property
    def with_raw_response(self) -> LiveStreamsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return LiveStreamsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LiveStreamsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return LiveStreamsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        advanced_playback_policies: Iterable[CreatePlaybackIdRequest] | Omit = omit,
        audio_only: bool | Omit = omit,
        embedded_subtitles: Iterable[live_stream_create_params.EmbeddedSubtitle] | Omit = omit,
        generated_subtitles: Iterable[live_stream_create_params.GeneratedSubtitle] | Omit = omit,
        latency_mode: Literal["low", "reduced", "standard"] | Omit = omit,
        low_latency: bool | Omit = omit,
        max_continuous_duration: int | Omit = omit,
        meta: LiveStreamMetadataParam | Omit = omit,
        new_asset_settings: AssetOptionsParam | Omit = omit,
        passthrough: str | Omit = omit,
        playback_policies: List[PlaybackPolicy] | Omit = omit,
        playback_policy: List[PlaybackPolicy] | Omit = omit,
        reconnect_slate_url: str | Omit = omit,
        reconnect_window: float | Omit = omit,
        reduced_latency: bool | Omit = omit,
        simulcast_targets: Iterable[live_stream_create_params.SimulcastTarget] | Omit = omit,
        test: bool | Omit = omit,
        use_slate_for_standard_latency: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Creates a new live stream.

        Once created, an encoder can connect to Mux via the
        specified stream key and begin streaming to an audience.

        Args:
          advanced_playback_policies: An array of playback policy objects that you want applied on this live stream
              and available through `playback_ids`. `advanced_playback_policies` must be used
              instead of `playback_policies` when creating a DRM playback ID.

          audio_only: Force the live stream to only process the audio track when the value is set to
              true. Mux drops the video track if broadcasted.

          embedded_subtitles: Describe the embedded closed caption contents of the incoming live stream.

          generated_subtitles: Configure the incoming live stream to include subtitles created with automatic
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

          latency_mode: Latency is the time from when the streamer transmits a frame of video to when
              you see it in the player. Set this as an alternative to setting low latency or
              reduced latency flags.

          low_latency: This field is deprecated. Please use `latency_mode` instead. Latency is the time
              from when the streamer transmits a frame of video to when you see it in the
              player. Setting this option will enable compatibility with the LL-HLS
              specification for low-latency streaming. This typically has lower latency than
              Reduced Latency streams, and cannot be combined with Reduced Latency.

          max_continuous_duration: The time in seconds a live stream may be continuously active before being
              disconnected. Defaults to 12 hours.

          meta: Customer provided metadata about this live stream.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          playback_policies: An array of playback policy names that you want applied to this live stream and
              available through `playback_ids`. Options include:

              - `"public"` (anyone with the playback URL can stream the live stream).
              - `"signed"` (an additional access token is required to play the live stream).

              If no `playback_policies` is set, the live stream will have no playback IDs and
              will therefore not be playable. For simplicity, a single string name can be used
              in place of the array in the case of only one playback policy.

          playback_policy: Deprecated. Use `playback_policies` instead, which accepts an identical type.

          reconnect_slate_url: The URL of the image file that Mux should download and use as slate media during
              interruptions of the live stream media. This file will be downloaded each time a
              new recorded asset is created from the live stream. If this is not set, the
              default slate media will be used.

          reconnect_window: When live streaming software disconnects from Mux, either intentionally or due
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

          reduced_latency: This field is deprecated. Please use `latency_mode` instead. Latency is the time
              from when the streamer transmits a frame of video to when you see it in the
              player. Set this if you want lower latency for your live stream. Read more here:
              https://mux.com/blog/reduced-latency-for-mux-live-streaming-now-available/

          test: Marks the live stream as a test live stream when the value is set to true. A
              test live stream can help evaluate the Mux Video APIs without incurring any
              cost. There is no limit on number of test live streams created. Test live
              streams are watermarked with the Mux logo and limited to 5 minutes. The test
              live stream is disabled after the stream is active for 5 mins and the recorded
              asset also deleted after 24 hours.

          use_slate_for_standard_latency: By default, Standard Latency live streams do not have slate media inserted while
              waiting for live streaming software to reconnect to Mux. Setting this to true
              enables slate insertion on a Standard Latency stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/video/v1/live-streams"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/live-streams",
            body=maybe_transform(
                {
                    "advanced_playback_policies": advanced_playback_policies,
                    "audio_only": audio_only,
                    "embedded_subtitles": embedded_subtitles,
                    "generated_subtitles": generated_subtitles,
                    "latency_mode": latency_mode,
                    "low_latency": low_latency,
                    "max_continuous_duration": max_continuous_duration,
                    "meta": meta,
                    "new_asset_settings": new_asset_settings,
                    "passthrough": passthrough,
                    "playback_policies": playback_policies,
                    "playback_policy": playback_policy,
                    "reconnect_slate_url": reconnect_slate_url,
                    "reconnect_window": reconnect_window,
                    "reduced_latency": reduced_latency,
                    "simulcast_targets": simulcast_targets,
                    "test": test,
                    "use_slate_for_standard_latency": use_slate_for_standard_latency,
                },
                live_stream_create_params.LiveStreamCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def retrieve(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Retrieves the details of a live stream that has previously been created.

        Supply
        the unique live stream ID that was returned from your previous request, and Mux
        will return the corresponding live stream information. The same information is
        returned when creating a live stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def update(
        self,
        live_stream_id: str,
        *,
        latency_mode: Literal["low", "reduced", "standard"] | Omit = omit,
        max_continuous_duration: int | Omit = omit,
        meta: LiveStreamMetadataParam | Omit = omit,
        new_asset_settings: live_stream_update_params.NewAssetSettings | Omit = omit,
        passthrough: str | Omit = omit,
        reconnect_slate_url: str | Omit = omit,
        reconnect_window: float | Omit = omit,
        use_slate_for_standard_latency: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Updates the parameters of a previously-created live stream.

        This currently
        supports a subset of variables. Supply the live stream ID and the updated
        parameters and Mux will return the corresponding live stream information. The
        information returned will be the same after update as for subsequent get live
        stream requests.

        Args:
          latency_mode: Latency is the time from when the streamer transmits a frame of video to when
              you see it in the player. Set this as an alternative to setting low latency or
              reduced latency flags.

          max_continuous_duration: The time in seconds a live stream may be continuously active before being
              disconnected. Defaults to 12 hours.

          meta: Customer provided metadata about this live stream.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          new_asset_settings: Updates the new asset settings to use to generate a new asset for this live
              stream. Only the `mp4_support`, `master_access`, and `video_quality` settings
              may be updated.

          passthrough: Arbitrary user-supplied metadata set for the live stream. Max 255 characters. In
              order to clear this value, the field should be included with an empty-string
              value.

          reconnect_slate_url: The URL of the image file that Mux should download and use as slate media during
              interruptions of the live stream media. This file will be downloaded each time a
              new recorded asset is created from the live stream. Set this to a blank string
              to clear the value so that the default slate media will be used.

          reconnect_window: When live streaming software disconnects from Mux, either intentionally or due
              to a drop in the network, the Reconnect Window is the time in seconds that Mux
              should wait for the streaming software to reconnect before considering the live
              stream finished and completing the recorded asset.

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

          use_slate_for_standard_latency: By default, Standard Latency live streams do not have slate media inserted while
              waiting for live streaming software to reconnect to Mux. Setting this to true
              enables slate insertion on a Standard Latency stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}", live_stream_id=live_stream_id),
            body=maybe_transform(
                {
                    "latency_mode": latency_mode,
                    "max_continuous_duration": max_continuous_duration,
                    "meta": meta,
                    "new_asset_settings": new_asset_settings,
                    "passthrough": passthrough,
                    "reconnect_slate_url": reconnect_slate_url,
                    "reconnect_window": reconnect_window,
                    "use_slate_for_standard_latency": use_slate_for_standard_latency,
                },
                live_stream_update_params.LiveStreamUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        status: Literal["active", "idle", "disabled"] | Omit = omit,
        stream_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[LiveStream]:
        """
        Lists the live streams that currently exist in the current environment.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          status: Filter response to return live streams with the specified status only

          stream_key: Filter response to return live stream for this stream key only

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/live-streams"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/live-streams",
            page=SyncBasePage[LiveStream],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "page": page,
                        "status": status,
                        "stream_key": stream_key,
                    },
                    live_stream_list_params.LiveStreamListParams,
                ),
            ),
            model=LiveStream,
        )

    def delete(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a live stream from the current environment.

        If the live stream is
        currently active and being streamed to, ingest will be terminated and the
        encoder will be disconnected.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def complete(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        (Optional) End the live stream recording immediately instead of waiting for the
        reconnect_window. `EXT-X-ENDLIST` tag is added to the HLS manifest which
        notifies the player that this live stream is over.

        Mux does not close the encoder connection immediately. Encoders are often
        configured to re-establish connections immediately which would result in a new
        recorded asset. For this reason, Mux waits for 60s before closing the connection
        with the encoder. This 60s timeframe is meant to give encoder operators a chance
        to disconnect from their end.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/complete", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def create_playback_id(
        self,
        live_stream_id: str,
        *,
        drm_configuration_id: str | Omit = omit,
        policy: PlaybackPolicy | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Create a new playback ID for this live stream, through which a viewer can watch
        the streamed content of the live stream.

        Args:
          drm_configuration_id: The DRM configuration used by this playback ID. Must only be set when `policy`
              is set to `drm`.

          policy: - `public` playback IDs are accessible by constructing an HLS URL like
                `https://stream.mux.com/${PLAYBACK_ID}`

              - `signed` playback IDs should be used with tokens
                `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See
                [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for
                details about creating tokens.

              - `drm` playback IDs are protected with DRM technologies.
                [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/playback-ids", live_stream_id=live_stream_id),
            body=maybe_transform(
                {
                    "drm_configuration_id": drm_configuration_id,
                    "policy": policy,
                },
                live_stream_create_playback_id_params.LiveStreamCreatePlaybackIdParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    def create_simulcast_target(
        self,
        live_stream_id: str,
        *,
        url: str,
        passthrough: str | Omit = omit,
        stream_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulcastTarget:
        """Create a simulcast target for the parent live stream.

        Simulcast target can only
        be created when the parent live stream is in idle state. Only one simulcast
        target can be created at a time with this API.

        Args:
          url: The RTMP(s) or SRT endpoint for a simulcast destination.

              - For RTMP(s) destinations, this should include the application name for the
                third party live streaming service, for example:
                `rtmp://live.example.com/app`.
              - For SRT destinations, this should be a fully formed SRT connection string, for
                example:
                `srt://srt-live.example.com:1234?streamid={stream_key}&passphrase={srt_passphrase}`.

              Note: SRT simulcast targets can only be used when an source is connected over
              SRT.

          passthrough: Arbitrary user-supplied metadata set by you when creating a simulcast target.

          stream_key: Stream Key represents a stream identifier on the third party live streaming
              service to send the parent live stream to. Only used for RTMP(s) simulcast
              destinations.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/simulcast-targets", live_stream_id=live_stream_id),
            body=maybe_transform(
                {
                    "url": url,
                    "passthrough": passthrough,
                    "stream_key": stream_key,
                },
                live_stream_create_simulcast_target_params.LiveStreamCreateSimulcastTargetParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SimulcastTarget]._unwrapper,
            ),
            cast_to=cast(Type[SimulcastTarget], DataWrapper[SimulcastTarget]),
        )

    def delete_new_asset_settings_static_renditions(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a live stream's static renditions settings for new assets.

        Further
        assets made via this live stream will not create static renditions unless
        re-added.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/new-asset-settings/static-renditions",
                live_stream_id=live_stream_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_playback_id(
        self,
        live_stream_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes the playback ID for the live stream.

        This will not disable ingest (as
        the live stream still exists). New attempts to play back the live stream will
        fail immediately. However, current viewers will be able to continue watching the
        stream for some period of time.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/playback-ids/{playback_id}",
                live_stream_id=live_stream_id,
                playback_id=playback_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def delete_simulcast_target(
        self,
        live_stream_id: str,
        simulcast_target_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete the simulcast target using the simulcast target ID returned when creating
        the simulcast target. Simulcast Target can only be deleted when the parent live
        stream is in idle state.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not simulcast_target_id:
            raise ValueError(
                f"Expected a non-empty value for `simulcast_target_id` but received {simulcast_target_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/simulcast-targets/{simulcast_target_id}",
                live_stream_id=live_stream_id,
                simulcast_target_id=simulcast_target_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def disable(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Disables a live stream, making it reject incoming RTMP streams until re-enabled.
        The API also ends the live stream recording immediately when active. Ending the
        live stream recording adds the `EXT-X-ENDLIST` tag to the HLS manifest which
        notifies the player that this live stream is over.

        Mux also closes the encoder connection immediately. Any attempt from the encoder
        to re-establish connection will fail till the live stream is re-enabled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/disable", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def enable(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Enables a live stream, allowing it to accept an incoming RTMP stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/enable", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def reset_stream_key(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """
        Reset a live stream key if you want to immediately stop the current stream key
        from working and create a new stream key that can be used for future broadcasts.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/reset-stream-key", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def retrieve_playback_id(
        self,
        live_stream_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Fetches information about a live stream's playback ID, through which a viewer
        can watch the streamed content from this live stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/playback-ids/{playback_id}",
                live_stream_id=live_stream_id,
                playback_id=playback_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    def retrieve_simulcast_target(
        self,
        live_stream_id: str,
        simulcast_target_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulcastTarget:
        """Retrieves the details of the simulcast target created for the parent live
        stream.

        Supply the unique live stream ID and simulcast target ID that was
        returned in the response of create simulcast target request, and Mux will return
        the corresponding information.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not simulcast_target_id:
            raise ValueError(
                f"Expected a non-empty value for `simulcast_target_id` but received {simulcast_target_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/simulcast-targets/{simulcast_target_id}",
                live_stream_id=live_stream_id,
                simulcast_target_id=simulcast_target_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SimulcastTarget]._unwrapper,
            ),
            cast_to=cast(Type[SimulcastTarget], DataWrapper[SimulcastTarget]),
        )

    def update_embedded_subtitles(
        self,
        live_stream_id: str,
        *,
        embedded_subtitles: Iterable[live_stream_update_embedded_subtitles_params.EmbeddedSubtitle] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Configures a live stream to receive embedded closed captions.

        The resulting
        Asset's subtitle text track will have `closed_captions: true` set.

        Args:
          embedded_subtitles: Describe the embedded closed caption contents of the incoming live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/embedded-subtitles", live_stream_id=live_stream_id
            ),
            body=maybe_transform(
                {"embedded_subtitles": embedded_subtitles},
                live_stream_update_embedded_subtitles_params.LiveStreamUpdateEmbeddedSubtitlesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def update_generated_subtitles(
        self,
        live_stream_id: str,
        *,
        generated_subtitles: Iterable[live_stream_update_generated_subtitles_params.GeneratedSubtitle] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """
        Updates a live stream's automatic-speech-recognition-generated subtitle
        configuration. Automatic speech recognition subtitles can be removed by sending
        an empty array in the request payload.

        Args:
          generated_subtitles: Update automated speech recognition subtitle configuration for a live stream. At
              most one subtitle track is allowed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/generated-subtitles", live_stream_id=live_stream_id
            ),
            body=maybe_transform(
                {"generated_subtitles": generated_subtitles},
                live_stream_update_generated_subtitles_params.LiveStreamUpdateGeneratedSubtitlesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def update_new_asset_settings_static_renditions(
        self,
        live_stream_id: str,
        *,
        static_renditions: Iterable[CreateStaticRenditionRequestParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Updates a live stream's static renditions settings for new assets.

        Further
        assets made via this live stream will create static renditions per the settings
        provided. You must provide all static renditions desired.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/new-asset-settings/static-renditions",
                live_stream_id=live_stream_id,
            ),
            body=maybe_transform(
                {"static_renditions": static_renditions},
                live_stream_update_new_asset_settings_static_renditions_params.LiveStreamUpdateNewAssetSettingsStaticRenditionsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )


class AsyncLiveStreamsResource(AsyncAPIResource):
    """A Live Stream represents a unique live stream of video being pushed to Mux.

    It includes configuration details (a Stream Key) for live broadcasting software/hardware and a Playback ID for playing the stream anywhere. Currently, RTMP is the only supported method of ingesting video. Use rtmp://global-live.mux.com:5222/app with the Live Stream's Stream Key for getting the video into Mux, and use https://stream.mux.com with the Live Stream's Playback ID for playback.

    A Live Stream can be used once for a specific event, or re-used forever. If you're building an application like Facebook Live or Twitch, you could create one Live Stream per user. This allows them to configure their broadcasting software once, and the Live Stream Playback ID will always show their latest stream.

    Each RTMP session creates a new video asset automatically. You can set up a webhook to be notified each time a broadcast (or Live Stream RTMP session) begins or ends with the video.live_stream.active and video.live_stream.idle events respectively. Assets that are created from a Live Stream have the same behavior as other Assets you create.

    Learn more about [how to go live in our guides](https://docs.mux.com/guides/start-live-streaming).
    """

    @cached_property
    def with_raw_response(self) -> AsyncLiveStreamsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncLiveStreamsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLiveStreamsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncLiveStreamsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        advanced_playback_policies: Iterable[CreatePlaybackIdRequest] | Omit = omit,
        audio_only: bool | Omit = omit,
        embedded_subtitles: Iterable[live_stream_create_params.EmbeddedSubtitle] | Omit = omit,
        generated_subtitles: Iterable[live_stream_create_params.GeneratedSubtitle] | Omit = omit,
        latency_mode: Literal["low", "reduced", "standard"] | Omit = omit,
        low_latency: bool | Omit = omit,
        max_continuous_duration: int | Omit = omit,
        meta: LiveStreamMetadataParam | Omit = omit,
        new_asset_settings: AssetOptionsParam | Omit = omit,
        passthrough: str | Omit = omit,
        playback_policies: List[PlaybackPolicy] | Omit = omit,
        playback_policy: List[PlaybackPolicy] | Omit = omit,
        reconnect_slate_url: str | Omit = omit,
        reconnect_window: float | Omit = omit,
        reduced_latency: bool | Omit = omit,
        simulcast_targets: Iterable[live_stream_create_params.SimulcastTarget] | Omit = omit,
        test: bool | Omit = omit,
        use_slate_for_standard_latency: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Creates a new live stream.

        Once created, an encoder can connect to Mux via the
        specified stream key and begin streaming to an audience.

        Args:
          advanced_playback_policies: An array of playback policy objects that you want applied on this live stream
              and available through `playback_ids`. `advanced_playback_policies` must be used
              instead of `playback_policies` when creating a DRM playback ID.

          audio_only: Force the live stream to only process the audio track when the value is set to
              true. Mux drops the video track if broadcasted.

          embedded_subtitles: Describe the embedded closed caption contents of the incoming live stream.

          generated_subtitles: Configure the incoming live stream to include subtitles created with automatic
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

          latency_mode: Latency is the time from when the streamer transmits a frame of video to when
              you see it in the player. Set this as an alternative to setting low latency or
              reduced latency flags.

          low_latency: This field is deprecated. Please use `latency_mode` instead. Latency is the time
              from when the streamer transmits a frame of video to when you see it in the
              player. Setting this option will enable compatibility with the LL-HLS
              specification for low-latency streaming. This typically has lower latency than
              Reduced Latency streams, and cannot be combined with Reduced Latency.

          max_continuous_duration: The time in seconds a live stream may be continuously active before being
              disconnected. Defaults to 12 hours.

          meta: Customer provided metadata about this live stream.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          playback_policies: An array of playback policy names that you want applied to this live stream and
              available through `playback_ids`. Options include:

              - `"public"` (anyone with the playback URL can stream the live stream).
              - `"signed"` (an additional access token is required to play the live stream).

              If no `playback_policies` is set, the live stream will have no playback IDs and
              will therefore not be playable. For simplicity, a single string name can be used
              in place of the array in the case of only one playback policy.

          playback_policy: Deprecated. Use `playback_policies` instead, which accepts an identical type.

          reconnect_slate_url: The URL of the image file that Mux should download and use as slate media during
              interruptions of the live stream media. This file will be downloaded each time a
              new recorded asset is created from the live stream. If this is not set, the
              default slate media will be used.

          reconnect_window: When live streaming software disconnects from Mux, either intentionally or due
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

          reduced_latency: This field is deprecated. Please use `latency_mode` instead. Latency is the time
              from when the streamer transmits a frame of video to when you see it in the
              player. Set this if you want lower latency for your live stream. Read more here:
              https://mux.com/blog/reduced-latency-for-mux-live-streaming-now-available/

          test: Marks the live stream as a test live stream when the value is set to true. A
              test live stream can help evaluate the Mux Video APIs without incurring any
              cost. There is no limit on number of test live streams created. Test live
              streams are watermarked with the Mux logo and limited to 5 minutes. The test
              live stream is disabled after the stream is active for 5 mins and the recorded
              asset also deleted after 24 hours.

          use_slate_for_standard_latency: By default, Standard Latency live streams do not have slate media inserted while
              waiting for live streaming software to reconnect to Mux. Setting this to true
              enables slate insertion on a Standard Latency stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/video/v1/live-streams"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/live-streams",
            body=await async_maybe_transform(
                {
                    "advanced_playback_policies": advanced_playback_policies,
                    "audio_only": audio_only,
                    "embedded_subtitles": embedded_subtitles,
                    "generated_subtitles": generated_subtitles,
                    "latency_mode": latency_mode,
                    "low_latency": low_latency,
                    "max_continuous_duration": max_continuous_duration,
                    "meta": meta,
                    "new_asset_settings": new_asset_settings,
                    "passthrough": passthrough,
                    "playback_policies": playback_policies,
                    "playback_policy": playback_policy,
                    "reconnect_slate_url": reconnect_slate_url,
                    "reconnect_window": reconnect_window,
                    "reduced_latency": reduced_latency,
                    "simulcast_targets": simulcast_targets,
                    "test": test,
                    "use_slate_for_standard_latency": use_slate_for_standard_latency,
                },
                live_stream_create_params.LiveStreamCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    async def retrieve(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Retrieves the details of a live stream that has previously been created.

        Supply
        the unique live stream ID that was returned from your previous request, and Mux
        will return the corresponding live stream information. The same information is
        returned when creating a live stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    async def update(
        self,
        live_stream_id: str,
        *,
        latency_mode: Literal["low", "reduced", "standard"] | Omit = omit,
        max_continuous_duration: int | Omit = omit,
        meta: LiveStreamMetadataParam | Omit = omit,
        new_asset_settings: live_stream_update_params.NewAssetSettings | Omit = omit,
        passthrough: str | Omit = omit,
        reconnect_slate_url: str | Omit = omit,
        reconnect_window: float | Omit = omit,
        use_slate_for_standard_latency: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Updates the parameters of a previously-created live stream.

        This currently
        supports a subset of variables. Supply the live stream ID and the updated
        parameters and Mux will return the corresponding live stream information. The
        information returned will be the same after update as for subsequent get live
        stream requests.

        Args:
          latency_mode: Latency is the time from when the streamer transmits a frame of video to when
              you see it in the player. Set this as an alternative to setting low latency or
              reduced latency flags.

          max_continuous_duration: The time in seconds a live stream may be continuously active before being
              disconnected. Defaults to 12 hours.

          meta: Customer provided metadata about this live stream.

              Note: This metadata may be publicly available via the video player. Do not
              include PII or sensitive information.

          new_asset_settings: Updates the new asset settings to use to generate a new asset for this live
              stream. Only the `mp4_support`, `master_access`, and `video_quality` settings
              may be updated.

          passthrough: Arbitrary user-supplied metadata set for the live stream. Max 255 characters. In
              order to clear this value, the field should be included with an empty-string
              value.

          reconnect_slate_url: The URL of the image file that Mux should download and use as slate media during
              interruptions of the live stream media. This file will be downloaded each time a
              new recorded asset is created from the live stream. Set this to a blank string
              to clear the value so that the default slate media will be used.

          reconnect_window: When live streaming software disconnects from Mux, either intentionally or due
              to a drop in the network, the Reconnect Window is the time in seconds that Mux
              should wait for the streaming software to reconnect before considering the live
              stream finished and completing the recorded asset.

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

          use_slate_for_standard_latency: By default, Standard Latency live streams do not have slate media inserted while
              waiting for live streaming software to reconnect to Mux. Setting this to true
              enables slate insertion on a Standard Latency stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._patch(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}", live_stream_id=live_stream_id),
            body=await async_maybe_transform(
                {
                    "latency_mode": latency_mode,
                    "max_continuous_duration": max_continuous_duration,
                    "meta": meta,
                    "new_asset_settings": new_asset_settings,
                    "passthrough": passthrough,
                    "reconnect_slate_url": reconnect_slate_url,
                    "reconnect_window": reconnect_window,
                    "use_slate_for_standard_latency": use_slate_for_standard_latency,
                },
                live_stream_update_params.LiveStreamUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        status: Literal["active", "idle", "disabled"] | Omit = omit,
        stream_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[LiveStream, AsyncBasePage[LiveStream]]:
        """
        Lists the live streams that currently exist in the current environment.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          status: Filter response to return live streams with the specified status only

          stream_key: Filter response to return live stream for this stream key only

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/live-streams"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/live-streams",
            page=AsyncBasePage[LiveStream],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "page": page,
                        "status": status,
                        "stream_key": stream_key,
                    },
                    live_stream_list_params.LiveStreamListParams,
                ),
            ),
            model=LiveStream,
        )

    async def delete(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a live stream from the current environment.

        If the live stream is
        currently active and being streamed to, ingest will be terminated and the
        encoder will be disconnected.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def complete(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        (Optional) End the live stream recording immediately instead of waiting for the
        reconnect_window. `EXT-X-ENDLIST` tag is added to the HLS manifest which
        notifies the player that this live stream is over.

        Mux does not close the encoder connection immediately. Encoders are often
        configured to re-establish connections immediately which would result in a new
        recorded asset. For this reason, Mux waits for 60s before closing the connection
        with the encoder. This 60s timeframe is meant to give encoder operators a chance
        to disconnect from their end.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/complete", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def create_playback_id(
        self,
        live_stream_id: str,
        *,
        drm_configuration_id: str | Omit = omit,
        policy: PlaybackPolicy | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Create a new playback ID for this live stream, through which a viewer can watch
        the streamed content of the live stream.

        Args:
          drm_configuration_id: The DRM configuration used by this playback ID. Must only be set when `policy`
              is set to `drm`.

          policy: - `public` playback IDs are accessible by constructing an HLS URL like
                `https://stream.mux.com/${PLAYBACK_ID}`

              - `signed` playback IDs should be used with tokens
                `https://stream.mux.com/${PLAYBACK_ID}?token={TOKEN}`. See
                [Secure video playback](https://docs.mux.com/guides/secure-video-playback) for
                details about creating tokens.

              - `drm` playback IDs are protected with DRM technologies.
                [See DRM documentation for more details](https://docs.mux.com/guides/protect-videos-with-drm).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/playback-ids", live_stream_id=live_stream_id),
            body=await async_maybe_transform(
                {
                    "drm_configuration_id": drm_configuration_id,
                    "policy": policy,
                },
                live_stream_create_playback_id_params.LiveStreamCreatePlaybackIdParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    async def create_simulcast_target(
        self,
        live_stream_id: str,
        *,
        url: str,
        passthrough: str | Omit = omit,
        stream_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulcastTarget:
        """Create a simulcast target for the parent live stream.

        Simulcast target can only
        be created when the parent live stream is in idle state. Only one simulcast
        target can be created at a time with this API.

        Args:
          url: The RTMP(s) or SRT endpoint for a simulcast destination.

              - For RTMP(s) destinations, this should include the application name for the
                third party live streaming service, for example:
                `rtmp://live.example.com/app`.
              - For SRT destinations, this should be a fully formed SRT connection string, for
                example:
                `srt://srt-live.example.com:1234?streamid={stream_key}&passphrase={srt_passphrase}`.

              Note: SRT simulcast targets can only be used when an source is connected over
              SRT.

          passthrough: Arbitrary user-supplied metadata set by you when creating a simulcast target.

          stream_key: Stream Key represents a stream identifier on the third party live streaming
              service to send the parent live stream to. Only used for RTMP(s) simulcast
              destinations.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/simulcast-targets", live_stream_id=live_stream_id),
            body=await async_maybe_transform(
                {
                    "url": url,
                    "passthrough": passthrough,
                    "stream_key": stream_key,
                },
                live_stream_create_simulcast_target_params.LiveStreamCreateSimulcastTargetParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SimulcastTarget]._unwrapper,
            ),
            cast_to=cast(Type[SimulcastTarget], DataWrapper[SimulcastTarget]),
        )

    async def delete_new_asset_settings_static_renditions(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a live stream's static renditions settings for new assets.

        Further
        assets made via this live stream will not create static renditions unless
        re-added.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/new-asset-settings/static-renditions",
                live_stream_id=live_stream_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_playback_id(
        self,
        live_stream_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes the playback ID for the live stream.

        This will not disable ingest (as
        the live stream still exists). New attempts to play back the live stream will
        fail immediately. However, current viewers will be able to continue watching the
        stream for some period of time.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/playback-ids/{playback_id}",
                live_stream_id=live_stream_id,
                playback_id=playback_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def delete_simulcast_target(
        self,
        live_stream_id: str,
        simulcast_target_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete the simulcast target using the simulcast target ID returned when creating
        the simulcast target. Simulcast Target can only be deleted when the parent live
        stream is in idle state.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not simulcast_target_id:
            raise ValueError(
                f"Expected a non-empty value for `simulcast_target_id` but received {simulcast_target_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/simulcast-targets/{simulcast_target_id}",
                live_stream_id=live_stream_id,
                simulcast_target_id=simulcast_target_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def disable(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Disables a live stream, making it reject incoming RTMP streams until re-enabled.
        The API also ends the live stream recording immediately when active. Ending the
        live stream recording adds the `EXT-X-ENDLIST` tag to the HLS manifest which
        notifies the player that this live stream is over.

        Mux also closes the encoder connection immediately. Any attempt from the encoder
        to re-establish connection will fail till the live stream is re-enabled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/disable", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def enable(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Enables a live stream, allowing it to accept an incoming RTMP stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/enable", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def reset_stream_key(
        self,
        live_stream_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """
        Reset a live stream key if you want to immediately stop the current stream key
        from working and create a new stream key that can be used for future broadcasts.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/video/v1/live-streams/{live_stream_id}/reset-stream-key", live_stream_id=live_stream_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    async def retrieve_playback_id(
        self,
        live_stream_id: str,
        playback_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackId:
        """
        Fetches information about a live stream's playback ID, through which a viewer
        can watch the streamed content from this live stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/playback-ids/{playback_id}",
                live_stream_id=live_stream_id,
                playback_id=playback_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[PlaybackId]._unwrapper,
            ),
            cast_to=cast(Type[PlaybackId], DataWrapper[PlaybackId]),
        )

    async def retrieve_simulcast_target(
        self,
        live_stream_id: str,
        simulcast_target_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SimulcastTarget:
        """Retrieves the details of the simulcast target created for the parent live
        stream.

        Supply the unique live stream ID and simulcast target ID that was
        returned in the response of create simulcast target request, and Mux will return
        the corresponding information.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        if not simulcast_target_id:
            raise ValueError(
                f"Expected a non-empty value for `simulcast_target_id` but received {simulcast_target_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/simulcast-targets/{simulcast_target_id}",
                live_stream_id=live_stream_id,
                simulcast_target_id=simulcast_target_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[SimulcastTarget]._unwrapper,
            ),
            cast_to=cast(Type[SimulcastTarget], DataWrapper[SimulcastTarget]),
        )

    async def update_embedded_subtitles(
        self,
        live_stream_id: str,
        *,
        embedded_subtitles: Iterable[live_stream_update_embedded_subtitles_params.EmbeddedSubtitle] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Configures a live stream to receive embedded closed captions.

        The resulting
        Asset's subtitle text track will have `closed_captions: true` set.

        Args:
          embedded_subtitles: Describe the embedded closed caption contents of the incoming live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/embedded-subtitles", live_stream_id=live_stream_id
            ),
            body=await async_maybe_transform(
                {"embedded_subtitles": embedded_subtitles},
                live_stream_update_embedded_subtitles_params.LiveStreamUpdateEmbeddedSubtitlesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    async def update_generated_subtitles(
        self,
        live_stream_id: str,
        *,
        generated_subtitles: Iterable[live_stream_update_generated_subtitles_params.GeneratedSubtitle] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """
        Updates a live stream's automatic-speech-recognition-generated subtitle
        configuration. Automatic speech recognition subtitles can be removed by sending
        an empty array in the request payload.

        Args:
          generated_subtitles: Update automated speech recognition subtitle configuration for a live stream. At
              most one subtitle track is allowed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/generated-subtitles", live_stream_id=live_stream_id
            ),
            body=await async_maybe_transform(
                {"generated_subtitles": generated_subtitles},
                live_stream_update_generated_subtitles_params.LiveStreamUpdateGeneratedSubtitlesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )

    async def update_new_asset_settings_static_renditions(
        self,
        live_stream_id: str,
        *,
        static_renditions: Iterable[CreateStaticRenditionRequestParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LiveStream:
        """Updates a live stream's static renditions settings for new assets.

        Further
        assets made via this live stream will create static renditions per the settings
        provided. You must provide all static renditions desired.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not live_stream_id:
            raise ValueError(f"Expected a non-empty value for `live_stream_id` but received {live_stream_id!r}")
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/live-streams/{live_stream_id}/new-asset-settings/static-renditions",
                live_stream_id=live_stream_id,
            ),
            body=await async_maybe_transform(
                {"static_renditions": static_renditions},
                live_stream_update_new_asset_settings_static_renditions_params.LiveStreamUpdateNewAssetSettingsStaticRenditionsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[LiveStream]._unwrapper,
            ),
            cast_to=cast(Type[LiveStream], DataWrapper[LiveStream]),
        )


class LiveStreamsResourceWithRawResponse:
    def __init__(self, live_streams: LiveStreamsResource) -> None:
        self._live_streams = live_streams

        self.create = to_raw_response_wrapper(
            live_streams.create,
        )
        self.retrieve = to_raw_response_wrapper(
            live_streams.retrieve,
        )
        self.update = to_raw_response_wrapper(
            live_streams.update,
        )
        self.list = to_raw_response_wrapper(
            live_streams.list,
        )
        self.delete = to_raw_response_wrapper(
            live_streams.delete,
        )
        self.complete = to_raw_response_wrapper(
            live_streams.complete,
        )
        self.create_playback_id = to_raw_response_wrapper(
            live_streams.create_playback_id,
        )
        self.create_simulcast_target = to_raw_response_wrapper(
            live_streams.create_simulcast_target,
        )
        self.delete_new_asset_settings_static_renditions = to_raw_response_wrapper(
            live_streams.delete_new_asset_settings_static_renditions,
        )
        self.delete_playback_id = to_raw_response_wrapper(
            live_streams.delete_playback_id,
        )
        self.delete_simulcast_target = to_raw_response_wrapper(
            live_streams.delete_simulcast_target,
        )
        self.disable = to_raw_response_wrapper(
            live_streams.disable,
        )
        self.enable = to_raw_response_wrapper(
            live_streams.enable,
        )
        self.reset_stream_key = to_raw_response_wrapper(
            live_streams.reset_stream_key,
        )
        self.retrieve_playback_id = to_raw_response_wrapper(
            live_streams.retrieve_playback_id,
        )
        self.retrieve_simulcast_target = to_raw_response_wrapper(
            live_streams.retrieve_simulcast_target,
        )
        self.update_embedded_subtitles = to_raw_response_wrapper(
            live_streams.update_embedded_subtitles,
        )
        self.update_generated_subtitles = to_raw_response_wrapper(
            live_streams.update_generated_subtitles,
        )
        self.update_new_asset_settings_static_renditions = to_raw_response_wrapper(
            live_streams.update_new_asset_settings_static_renditions,
        )


class AsyncLiveStreamsResourceWithRawResponse:
    def __init__(self, live_streams: AsyncLiveStreamsResource) -> None:
        self._live_streams = live_streams

        self.create = async_to_raw_response_wrapper(
            live_streams.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            live_streams.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            live_streams.update,
        )
        self.list = async_to_raw_response_wrapper(
            live_streams.list,
        )
        self.delete = async_to_raw_response_wrapper(
            live_streams.delete,
        )
        self.complete = async_to_raw_response_wrapper(
            live_streams.complete,
        )
        self.create_playback_id = async_to_raw_response_wrapper(
            live_streams.create_playback_id,
        )
        self.create_simulcast_target = async_to_raw_response_wrapper(
            live_streams.create_simulcast_target,
        )
        self.delete_new_asset_settings_static_renditions = async_to_raw_response_wrapper(
            live_streams.delete_new_asset_settings_static_renditions,
        )
        self.delete_playback_id = async_to_raw_response_wrapper(
            live_streams.delete_playback_id,
        )
        self.delete_simulcast_target = async_to_raw_response_wrapper(
            live_streams.delete_simulcast_target,
        )
        self.disable = async_to_raw_response_wrapper(
            live_streams.disable,
        )
        self.enable = async_to_raw_response_wrapper(
            live_streams.enable,
        )
        self.reset_stream_key = async_to_raw_response_wrapper(
            live_streams.reset_stream_key,
        )
        self.retrieve_playback_id = async_to_raw_response_wrapper(
            live_streams.retrieve_playback_id,
        )
        self.retrieve_simulcast_target = async_to_raw_response_wrapper(
            live_streams.retrieve_simulcast_target,
        )
        self.update_embedded_subtitles = async_to_raw_response_wrapper(
            live_streams.update_embedded_subtitles,
        )
        self.update_generated_subtitles = async_to_raw_response_wrapper(
            live_streams.update_generated_subtitles,
        )
        self.update_new_asset_settings_static_renditions = async_to_raw_response_wrapper(
            live_streams.update_new_asset_settings_static_renditions,
        )


class LiveStreamsResourceWithStreamingResponse:
    def __init__(self, live_streams: LiveStreamsResource) -> None:
        self._live_streams = live_streams

        self.create = to_streamed_response_wrapper(
            live_streams.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            live_streams.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            live_streams.update,
        )
        self.list = to_streamed_response_wrapper(
            live_streams.list,
        )
        self.delete = to_streamed_response_wrapper(
            live_streams.delete,
        )
        self.complete = to_streamed_response_wrapper(
            live_streams.complete,
        )
        self.create_playback_id = to_streamed_response_wrapper(
            live_streams.create_playback_id,
        )
        self.create_simulcast_target = to_streamed_response_wrapper(
            live_streams.create_simulcast_target,
        )
        self.delete_new_asset_settings_static_renditions = to_streamed_response_wrapper(
            live_streams.delete_new_asset_settings_static_renditions,
        )
        self.delete_playback_id = to_streamed_response_wrapper(
            live_streams.delete_playback_id,
        )
        self.delete_simulcast_target = to_streamed_response_wrapper(
            live_streams.delete_simulcast_target,
        )
        self.disable = to_streamed_response_wrapper(
            live_streams.disable,
        )
        self.enable = to_streamed_response_wrapper(
            live_streams.enable,
        )
        self.reset_stream_key = to_streamed_response_wrapper(
            live_streams.reset_stream_key,
        )
        self.retrieve_playback_id = to_streamed_response_wrapper(
            live_streams.retrieve_playback_id,
        )
        self.retrieve_simulcast_target = to_streamed_response_wrapper(
            live_streams.retrieve_simulcast_target,
        )
        self.update_embedded_subtitles = to_streamed_response_wrapper(
            live_streams.update_embedded_subtitles,
        )
        self.update_generated_subtitles = to_streamed_response_wrapper(
            live_streams.update_generated_subtitles,
        )
        self.update_new_asset_settings_static_renditions = to_streamed_response_wrapper(
            live_streams.update_new_asset_settings_static_renditions,
        )


class AsyncLiveStreamsResourceWithStreamingResponse:
    def __init__(self, live_streams: AsyncLiveStreamsResource) -> None:
        self._live_streams = live_streams

        self.create = async_to_streamed_response_wrapper(
            live_streams.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            live_streams.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            live_streams.update,
        )
        self.list = async_to_streamed_response_wrapper(
            live_streams.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            live_streams.delete,
        )
        self.complete = async_to_streamed_response_wrapper(
            live_streams.complete,
        )
        self.create_playback_id = async_to_streamed_response_wrapper(
            live_streams.create_playback_id,
        )
        self.create_simulcast_target = async_to_streamed_response_wrapper(
            live_streams.create_simulcast_target,
        )
        self.delete_new_asset_settings_static_renditions = async_to_streamed_response_wrapper(
            live_streams.delete_new_asset_settings_static_renditions,
        )
        self.delete_playback_id = async_to_streamed_response_wrapper(
            live_streams.delete_playback_id,
        )
        self.delete_simulcast_target = async_to_streamed_response_wrapper(
            live_streams.delete_simulcast_target,
        )
        self.disable = async_to_streamed_response_wrapper(
            live_streams.disable,
        )
        self.enable = async_to_streamed_response_wrapper(
            live_streams.enable,
        )
        self.reset_stream_key = async_to_streamed_response_wrapper(
            live_streams.reset_stream_key,
        )
        self.retrieve_playback_id = async_to_streamed_response_wrapper(
            live_streams.retrieve_playback_id,
        )
        self.retrieve_simulcast_target = async_to_streamed_response_wrapper(
            live_streams.retrieve_simulcast_target,
        )
        self.update_embedded_subtitles = async_to_streamed_response_wrapper(
            live_streams.update_embedded_subtitles,
        )
        self.update_generated_subtitles = async_to_streamed_response_wrapper(
            live_streams.update_generated_subtitles,
        )
        self.update_new_asset_settings_static_renditions = async_to_streamed_response_wrapper(
            live_streams.update_new_asset_settings_static_renditions,
        )
