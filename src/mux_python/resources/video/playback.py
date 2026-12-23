# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ...types.video import (
    playback_hls_params,
    playback_track_params,
    playback_animated_params,
    playback_chapters_params,
    playback_thumbnail_params,
    playback_storyboard_params,
    playback_transcript_params,
    playback_storyboard_vtt_params,
    playback_storyboard_meta_params,
    playback_static_rendition_params,
)
from ..._base_client import make_request_options
from ...types.video.storyboard_metadata import StoryboardMetadata
from ...types.video.playback_chapters_response import PlaybackChaptersResponse

__all__ = ["PlaybackResource", "AsyncPlaybackResource"]


class PlaybackResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PlaybackResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return PlaybackResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PlaybackResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return PlaybackResourceWithStreamingResponse(self)

    def animated(
        self,
        playback_id: str,
        extension: Literal["gif", "webp"],
        *,
        token: str | Omit = omit,
        end: float | Omit = omit,
        fps: int | Omit = omit,
        height: int | Omit = omit,
        start: float | Omit = omit,
        width: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        [Fetch an animated GIF or WebP image](https://docs.mux.com/guides/get-images-from-a-video#get-an-animated-gif-from-a-video)
        from a video segment with optional transformations.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          end: The time (in seconds) of the video timeline where the GIF ends. Defaults to 5
              seconds after the start. Maximum total duration of GIF is limited to 10 seconds;
              minimum total duration of GIF is 250ms.

          fps: The frame rate of the generated GIF. Defaults to 15 fps. Max 30 fps.

          height: The height in pixels of the animated GIF. The default height is determined by
              preserving aspect ratio with the width provided. Maximum height is 640px.

          start: The time (in seconds) of the video timeline where the animated GIF should begin.
              Defaults to 0.

          width: The width in pixels of the animated GIF. Default is 320px, or if height is
              provided, the width is determined by preserving aspect ratio with the height.
              Max width is 640px.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not extension:
            raise ValueError(f"Expected a non-empty value for `extension` but received {extension!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/animated.{extension}", playback_id=playback_id, extension=extension),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "token": token,
                        "end": end,
                        "fps": fps,
                        "height": height,
                        "start": start,
                        "width": width,
                    },
                    playback_animated_params.PlaybackAnimatedParams,
                ),
                security={},
            ),
            cast_to=BinaryAPIResponse,
        )

    def chapters(
        self,
        playback_id: str,
        track_id: str,
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackChaptersResponse:
        """Fetch the chapters for an asset as JSON.

        This is only possible for assets with a
        text track where `text_type` is `chapters`.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        return self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/chapters/{track_id}.json", playback_id=playback_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"token": token}, playback_chapters_params.PlaybackChaptersParams),
                security={},
            ),
            cast_to=PlaybackChaptersResponse,
        )

    def hls(
        self,
        playback_id: str,
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        default_subtitles_lang: str | Omit = omit,
        exclude_pdt: bool | Omit = omit,
        max_resolution: Literal["270p", "360p", "480p", "540p", "720p", "1080p", "1440p", "2160p"] | Omit = omit,
        min_resolution: Literal["270p", "360p", "480p", "540p", "720p", "1080p", "1440p", "2160p"] | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        redundant_streams: bool | Omit = omit,
        rendition_order: Literal["desc"] | Omit = omit,
        roku_trick_play: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Fetch an HLS (HTTP Live Streaming) playlist for the specified video asset, with
        optional query parameters to
        [modify playback behavior](https://docs.mux.com/guides/modify-playback-behavior).

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          default_subtitles_lang: Set the
              [default subtitles/captions language](https://docs.mux.com/guides/add-subtitles-to-your-videos#showing-subtitles-by-default)
              (BCP47 compliant language code).

          exclude_pdt: If set to true, EXT-X-PROGRAM-DATE-TIME tags will be omitted from HLS manifests
              for assets from live streams.

          max_resolution: Set the
              [maximum resolution](https://docs.mux.com/guides/control-playback-resolution#specify-maximum-resolution)
              of renditions included in the manifest.

          min_resolution: Set the
              [minimum resolution](https://docs.mux.com/guides/control-playback-resolution#specify-minimum-resolution)
              of renditions included in the manifest.

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          redundant_streams: Include
              [HLS redundant streams](https://docs.mux.com/guides/play-your-videos#add-delivery-redundancy-with-redundant-streams)
              in the manifest.

          rendition_order: Set the logic to
              [order renditions in the HLS manifest](https://www.mux.com/blog/more-tools-to-control-playback-behavior-min-resolution-and-rendition-order#rendition_order).

          roku_trick_play: Add support for
              [timeline hover previews on Roku devices](https://docs.mux.com/guides/create-timeline-hover-previews#roku-trick-play).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "application/vnd.apple.mpegurl", **(extra_headers or {})}
        return self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}.m3u8", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "default_subtitles_lang": default_subtitles_lang,
                        "exclude_pdt": exclude_pdt,
                        "max_resolution": max_resolution,
                        "min_resolution": min_resolution,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                        "redundant_streams": redundant_streams,
                        "rendition_order": rendition_order,
                        "roku_trick_play": roku_trick_play,
                    },
                    playback_hls_params.PlaybackHlsParams,
                ),
                security={},
            ),
            cast_to=BinaryAPIResponse,
        )

    def static_rendition(
        self,
        playback_id: str,
        filename: Literal["capped-1080p.mp4", "audio.m4a", "low.mp4", "medium.mp4", "high.mp4"],
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Fetch a static rendition (usually an MP4 or M4A file) of the specified video
        asset. [MP4 Support](https://docs.mux.com/guides/enable-static-mp4-renditions)
        must be enabled on the asset before using these URLs.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not filename:
            raise ValueError(f"Expected a non-empty value for `filename` but received {filename!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/{filename}", playback_id=playback_id, filename=filename),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"token": token}, playback_static_rendition_params.PlaybackStaticRenditionParams),
                security={},
            ),
            cast_to=BinaryAPIResponse,
        )

    def storyboard(
        self,
        playback_id: str,
        extension: Literal["jpg", "png", "webp"],
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Fetch a storyboard image composed of multiple thumbnails for use in
        [timeline hover previews](https://docs.mux.com/guides/create-timeline-hover-previews).

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not extension:
            raise ValueError(f"Expected a non-empty value for `extension` but received {extension!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/storyboard.{extension}", playback_id=playback_id, extension=extension),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                    },
                    playback_storyboard_params.PlaybackStoryboardParams,
                ),
                security={},
            ),
            cast_to=BinaryAPIResponse,
        )

    def storyboard_meta(
        self,
        playback_id: str,
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        format: Literal["jpg", "png", "webp"] | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StoryboardMetadata:
        """
        Fetch metadata for the
        [storyboard image in JSON format](https://docs.mux.com/guides/create-timeline-hover-previews#json),
        detailing the coordinates and time ranges of each thumbnail.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          format: The format of the storyboard image URL in the response. Can be either 'jpg',
              'png', or 'webp'. Defaults to 'jpg'.

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/storyboard.json", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "format": format,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                    },
                    playback_storyboard_meta_params.PlaybackStoryboardMetaParams,
                ),
                security={},
            ),
            cast_to=StoryboardMetadata,
        )

    def storyboard_vtt(
        self,
        playback_id: str,
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> str:
        """
        Fetch metadata for the
        [storyboard image in WebVTT format](https://docs.mux.com/guides/create-timeline-hover-previews#webvtt),
        detailing the coordinates and time ranges of each thumbnail.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "text/vtt", **(extra_headers or {})}
        return self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/storyboard.vtt", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                    },
                    playback_storyboard_vtt_params.PlaybackStoryboardVttParams,
                ),
                security={},
            ),
            cast_to=str,
        )

    def thumbnail(
        self,
        playback_id: str,
        extension: Literal["jpg", "png", "webp"],
        *,
        token: str | Omit = omit,
        fit_mode: Literal["preserve", "stretch", "crop", "smartcrop", "pad"] | Omit = omit,
        flip_h: bool | Omit = omit,
        flip_v: bool | Omit = omit,
        height: int | Omit = omit,
        latest: bool | Omit = omit,
        program_time: int | Omit = omit,
        rotate: Literal[90, 180, 270] | Omit = omit,
        time: float | Omit = omit,
        width: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        [Fetch a thumbnail image from a video](https://docs.mux.com/guides/get-images-from-a-video)
        at a specified time with optional transformations.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          fit_mode: How to fit a thumbnail within the specified width + height.

          flip_h: Flip the image left-right after performing all other transformations.

          flip_v: Flip the image top-bottom after performing all other transformations.

          height: The height of the thumbnail (in pixels). Defaults to the height of the original
              video.

          latest: When set to `true`, pulls the latest thumbnail from the playback ID of an
              ongoing live stream. Can only be used with live streams. Can be used to build
              moderation and classification workflows,
              [see documentation for more details](https://mux.com/docs/guides/get-images-from-a-video#getting-the-latest-thumbnail-from-a-live-stream).

          program_time: Set the time of the thumbnail for an asset created from a live stream when using
              the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          rotate: Rotate the image clockwise by the given number of degrees.

          time: The time (in seconds) of the video timeline where the image should be pulled.
              Defaults to the middle of the original video.

          width: The width of the thumbnail (in pixels). Defaults to the width of the original
              video.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not extension:
            raise ValueError(f"Expected a non-empty value for `extension` but received {extension!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/thumbnail.{extension}", playback_id=playback_id, extension=extension),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "token": token,
                        "fit_mode": fit_mode,
                        "flip_h": flip_h,
                        "flip_v": flip_v,
                        "height": height,
                        "latest": latest,
                        "program_time": program_time,
                        "rotate": rotate,
                        "time": time,
                        "width": width,
                    },
                    playback_thumbnail_params.PlaybackThumbnailParams,
                ),
                security={},
            ),
            cast_to=BinaryAPIResponse,
        )

    def track(
        self,
        playback_id: str,
        track_id: str,
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> str:
        """
        Fetch a standalone WebVTT version of a text track from an asset.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        extra_headers = {"Accept": "text/vtt", **(extra_headers or {})}
        return self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/text/{track_id}.vtt", playback_id=playback_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"token": token}, playback_track_params.PlaybackTrackParams),
                security={},
            ),
            cast_to=str,
        )

    def transcript(
        self,
        playback_id: str,
        track_id: str,
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> str:
        """
        Fetch a plain text
        [transcript](https://docs.mux.com/guides/add-autogenerated-captions-and-use-transcripts#retrieve-a-transcript)
        of a text track from an asset.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        extra_headers = {"Accept": "text/plain", **(extra_headers or {})}
        return self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/text/{track_id}.txt", playback_id=playback_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"token": token}, playback_transcript_params.PlaybackTranscriptParams),
                security={},
            ),
            cast_to=str,
        )


class AsyncPlaybackResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPlaybackResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPlaybackResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPlaybackResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncPlaybackResourceWithStreamingResponse(self)

    async def animated(
        self,
        playback_id: str,
        extension: Literal["gif", "webp"],
        *,
        token: str | Omit = omit,
        end: float | Omit = omit,
        fps: int | Omit = omit,
        height: int | Omit = omit,
        start: float | Omit = omit,
        width: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        [Fetch an animated GIF or WebP image](https://docs.mux.com/guides/get-images-from-a-video#get-an-animated-gif-from-a-video)
        from a video segment with optional transformations.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          end: The time (in seconds) of the video timeline where the GIF ends. Defaults to 5
              seconds after the start. Maximum total duration of GIF is limited to 10 seconds;
              minimum total duration of GIF is 250ms.

          fps: The frame rate of the generated GIF. Defaults to 15 fps. Max 30 fps.

          height: The height in pixels of the animated GIF. The default height is determined by
              preserving aspect ratio with the width provided. Maximum height is 640px.

          start: The time (in seconds) of the video timeline where the animated GIF should begin.
              Defaults to 0.

          width: The width in pixels of the animated GIF. Default is 320px, or if height is
              provided, the width is determined by preserving aspect ratio with the height.
              Max width is 640px.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not extension:
            raise ValueError(f"Expected a non-empty value for `extension` but received {extension!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return await self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/animated.{extension}", playback_id=playback_id, extension=extension),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "token": token,
                        "end": end,
                        "fps": fps,
                        "height": height,
                        "start": start,
                        "width": width,
                    },
                    playback_animated_params.PlaybackAnimatedParams,
                ),
                security={},
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def chapters(
        self,
        playback_id: str,
        track_id: str,
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaybackChaptersResponse:
        """Fetch the chapters for an asset as JSON.

        This is only possible for assets with a
        text track where `text_type` is `chapters`.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        return await self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/chapters/{track_id}.json", playback_id=playback_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"token": token}, playback_chapters_params.PlaybackChaptersParams),
                security={},
            ),
            cast_to=PlaybackChaptersResponse,
        )

    async def hls(
        self,
        playback_id: str,
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        default_subtitles_lang: str | Omit = omit,
        exclude_pdt: bool | Omit = omit,
        max_resolution: Literal["270p", "360p", "480p", "540p", "720p", "1080p", "1440p", "2160p"] | Omit = omit,
        min_resolution: Literal["270p", "360p", "480p", "540p", "720p", "1080p", "1440p", "2160p"] | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        redundant_streams: bool | Omit = omit,
        rendition_order: Literal["desc"] | Omit = omit,
        roku_trick_play: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Fetch an HLS (HTTP Live Streaming) playlist for the specified video asset, with
        optional query parameters to
        [modify playback behavior](https://docs.mux.com/guides/modify-playback-behavior).

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          default_subtitles_lang: Set the
              [default subtitles/captions language](https://docs.mux.com/guides/add-subtitles-to-your-videos#showing-subtitles-by-default)
              (BCP47 compliant language code).

          exclude_pdt: If set to true, EXT-X-PROGRAM-DATE-TIME tags will be omitted from HLS manifests
              for assets from live streams.

          max_resolution: Set the
              [maximum resolution](https://docs.mux.com/guides/control-playback-resolution#specify-maximum-resolution)
              of renditions included in the manifest.

          min_resolution: Set the
              [minimum resolution](https://docs.mux.com/guides/control-playback-resolution#specify-minimum-resolution)
              of renditions included in the manifest.

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          redundant_streams: Include
              [HLS redundant streams](https://docs.mux.com/guides/play-your-videos#add-delivery-redundancy-with-redundant-streams)
              in the manifest.

          rendition_order: Set the logic to
              [order renditions in the HLS manifest](https://www.mux.com/blog/more-tools-to-control-playback-behavior-min-resolution-and-rendition-order#rendition_order).

          roku_trick_play: Add support for
              [timeline hover previews on Roku devices](https://docs.mux.com/guides/create-timeline-hover-previews#roku-trick-play).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "application/vnd.apple.mpegurl", **(extra_headers or {})}
        return await self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}.m3u8", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "default_subtitles_lang": default_subtitles_lang,
                        "exclude_pdt": exclude_pdt,
                        "max_resolution": max_resolution,
                        "min_resolution": min_resolution,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                        "redundant_streams": redundant_streams,
                        "rendition_order": rendition_order,
                        "roku_trick_play": roku_trick_play,
                    },
                    playback_hls_params.PlaybackHlsParams,
                ),
                security={},
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def static_rendition(
        self,
        playback_id: str,
        filename: Literal["capped-1080p.mp4", "audio.m4a", "low.mp4", "medium.mp4", "high.mp4"],
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Fetch a static rendition (usually an MP4 or M4A file) of the specified video
        asset. [MP4 Support](https://docs.mux.com/guides/enable-static-mp4-renditions)
        must be enabled on the asset before using these URLs.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not filename:
            raise ValueError(f"Expected a non-empty value for `filename` but received {filename!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return await self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/{filename}", playback_id=playback_id, filename=filename),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"token": token}, playback_static_rendition_params.PlaybackStaticRenditionParams
                ),
                security={},
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def storyboard(
        self,
        playback_id: str,
        extension: Literal["jpg", "png", "webp"],
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Fetch a storyboard image composed of multiple thumbnails for use in
        [timeline hover previews](https://docs.mux.com/guides/create-timeline-hover-previews).

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not extension:
            raise ValueError(f"Expected a non-empty value for `extension` but received {extension!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return await self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/storyboard.{extension}", playback_id=playback_id, extension=extension),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                    },
                    playback_storyboard_params.PlaybackStoryboardParams,
                ),
                security={},
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def storyboard_meta(
        self,
        playback_id: str,
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        format: Literal["jpg", "png", "webp"] | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StoryboardMetadata:
        """
        Fetch metadata for the
        [storyboard image in JSON format](https://docs.mux.com/guides/create-timeline-hover-previews#json),
        detailing the coordinates and time ranges of each thumbnail.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          format: The format of the storyboard image URL in the response. Can be either 'jpg',
              'png', or 'webp'. Defaults to 'jpg'.

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        return await self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/storyboard.json", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "format": format,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                    },
                    playback_storyboard_meta_params.PlaybackStoryboardMetaParams,
                ),
                security={},
            ),
            cast_to=StoryboardMetadata,
        )

    async def storyboard_vtt(
        self,
        playback_id: str,
        *,
        token: str | Omit = omit,
        asset_end_time: float | Omit = omit,
        asset_start_time: float | Omit = omit,
        program_end_time: int | Omit = omit,
        program_start_time: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> str:
        """
        Fetch metadata for the
        [storyboard image in WebVTT format](https://docs.mux.com/guides/create-timeline-hover-previews#webvtt),
        detailing the coordinates and time ranges of each thumbnail.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          asset_end_time: Set the relative end time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          asset_start_time: Set the relative start time of the asset (in seconds) when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).

          program_end_time: Set the end time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          program_start_time: Set the start time of the asset created from a live stream when using the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        extra_headers = {"Accept": "text/vtt", **(extra_headers or {})}
        return await self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/storyboard.vtt", playback_id=playback_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "token": token,
                        "asset_end_time": asset_end_time,
                        "asset_start_time": asset_start_time,
                        "program_end_time": program_end_time,
                        "program_start_time": program_start_time,
                    },
                    playback_storyboard_vtt_params.PlaybackStoryboardVttParams,
                ),
                security={},
            ),
            cast_to=str,
        )

    async def thumbnail(
        self,
        playback_id: str,
        extension: Literal["jpg", "png", "webp"],
        *,
        token: str | Omit = omit,
        fit_mode: Literal["preserve", "stretch", "crop", "smartcrop", "pad"] | Omit = omit,
        flip_h: bool | Omit = omit,
        flip_v: bool | Omit = omit,
        height: int | Omit = omit,
        latest: bool | Omit = omit,
        program_time: int | Omit = omit,
        rotate: Literal[90, 180, 270] | Omit = omit,
        time: float | Omit = omit,
        width: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        [Fetch a thumbnail image from a video](https://docs.mux.com/guides/get-images-from-a-video)
        at a specified time with optional transformations.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          fit_mode: How to fit a thumbnail within the specified width + height.

          flip_h: Flip the image left-right after performing all other transformations.

          flip_v: Flip the image top-bottom after performing all other transformations.

          height: The height of the thumbnail (in pixels). Defaults to the height of the original
              video.

          latest: When set to `true`, pulls the latest thumbnail from the playback ID of an
              ongoing live stream. Can only be used with live streams. Can be used to build
              moderation and classification workflows,
              [see documentation for more details](https://mux.com/docs/guides/get-images-from-a-video#getting-the-latest-thumbnail-from-a-live-stream).

          program_time: Set the time of the thumbnail for an asset created from a live stream when using
              the
              [instant clipping feature](https://docs.mux.com/guides/create-instant-clips).
              The timestamp should be provided as an epoch integer, and is compared to the
              program date time (PDT) generated by a live stream.

          rotate: Rotate the image clockwise by the given number of degrees.

          time: The time (in seconds) of the video timeline where the image should be pulled.
              Defaults to the middle of the original video.

          width: The width of the thumbnail (in pixels). Defaults to the width of the original
              video.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not extension:
            raise ValueError(f"Expected a non-empty value for `extension` but received {extension!r}")
        extra_headers = {"Accept": "application/binary", **(extra_headers or {})}
        return await self._get(
            ("https://image.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/thumbnail.{extension}", playback_id=playback_id, extension=extension),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "token": token,
                        "fit_mode": fit_mode,
                        "flip_h": flip_h,
                        "flip_v": flip_v,
                        "height": height,
                        "latest": latest,
                        "program_time": program_time,
                        "rotate": rotate,
                        "time": time,
                        "width": width,
                    },
                    playback_thumbnail_params.PlaybackThumbnailParams,
                ),
                security={},
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def track(
        self,
        playback_id: str,
        track_id: str,
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> str:
        """
        Fetch a standalone WebVTT version of a text track from an asset.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        extra_headers = {"Accept": "text/vtt", **(extra_headers or {})}
        return await self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/text/{track_id}.vtt", playback_id=playback_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"token": token}, playback_track_params.PlaybackTrackParams),
                security={},
            ),
            cast_to=str,
        )

    async def transcript(
        self,
        playback_id: str,
        track_id: str,
        *,
        token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> str:
        """
        Fetch a plain text
        [transcript](https://docs.mux.com/guides/add-autogenerated-captions-and-use-transcripts#retrieve-a-transcript)
        of a text track from an asset.

        Args:
          token: Signed token (JWT) for
              [secure video playback](https://docs.mux.com/guides/secure-video-playback).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not playback_id:
            raise ValueError(f"Expected a non-empty value for `playback_id` but received {playback_id!r}")
        if not track_id:
            raise ValueError(f"Expected a non-empty value for `track_id` but received {track_id!r}")
        extra_headers = {"Accept": "text/plain", **(extra_headers or {})}
        return await self._get(
            ("https://stream.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/{playback_id}/text/{track_id}.txt", playback_id=playback_id, track_id=track_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"token": token}, playback_transcript_params.PlaybackTranscriptParams
                ),
                security={},
            ),
            cast_to=str,
        )


class PlaybackResourceWithRawResponse:
    def __init__(self, playback: PlaybackResource) -> None:
        self._playback = playback

        self.animated = to_custom_raw_response_wrapper(
            playback.animated,
            BinaryAPIResponse,
        )
        self.chapters = to_raw_response_wrapper(
            playback.chapters,
        )
        self.hls = to_custom_raw_response_wrapper(
            playback.hls,
            BinaryAPIResponse,
        )
        self.static_rendition = to_custom_raw_response_wrapper(
            playback.static_rendition,
            BinaryAPIResponse,
        )
        self.storyboard = to_custom_raw_response_wrapper(
            playback.storyboard,
            BinaryAPIResponse,
        )
        self.storyboard_meta = to_raw_response_wrapper(
            playback.storyboard_meta,
        )
        self.storyboard_vtt = to_raw_response_wrapper(
            playback.storyboard_vtt,
        )
        self.thumbnail = to_custom_raw_response_wrapper(
            playback.thumbnail,
            BinaryAPIResponse,
        )
        self.track = to_raw_response_wrapper(
            playback.track,
        )
        self.transcript = to_raw_response_wrapper(
            playback.transcript,
        )


class AsyncPlaybackResourceWithRawResponse:
    def __init__(self, playback: AsyncPlaybackResource) -> None:
        self._playback = playback

        self.animated = async_to_custom_raw_response_wrapper(
            playback.animated,
            AsyncBinaryAPIResponse,
        )
        self.chapters = async_to_raw_response_wrapper(
            playback.chapters,
        )
        self.hls = async_to_custom_raw_response_wrapper(
            playback.hls,
            AsyncBinaryAPIResponse,
        )
        self.static_rendition = async_to_custom_raw_response_wrapper(
            playback.static_rendition,
            AsyncBinaryAPIResponse,
        )
        self.storyboard = async_to_custom_raw_response_wrapper(
            playback.storyboard,
            AsyncBinaryAPIResponse,
        )
        self.storyboard_meta = async_to_raw_response_wrapper(
            playback.storyboard_meta,
        )
        self.storyboard_vtt = async_to_raw_response_wrapper(
            playback.storyboard_vtt,
        )
        self.thumbnail = async_to_custom_raw_response_wrapper(
            playback.thumbnail,
            AsyncBinaryAPIResponse,
        )
        self.track = async_to_raw_response_wrapper(
            playback.track,
        )
        self.transcript = async_to_raw_response_wrapper(
            playback.transcript,
        )


class PlaybackResourceWithStreamingResponse:
    def __init__(self, playback: PlaybackResource) -> None:
        self._playback = playback

        self.animated = to_custom_streamed_response_wrapper(
            playback.animated,
            StreamedBinaryAPIResponse,
        )
        self.chapters = to_streamed_response_wrapper(
            playback.chapters,
        )
        self.hls = to_custom_streamed_response_wrapper(
            playback.hls,
            StreamedBinaryAPIResponse,
        )
        self.static_rendition = to_custom_streamed_response_wrapper(
            playback.static_rendition,
            StreamedBinaryAPIResponse,
        )
        self.storyboard = to_custom_streamed_response_wrapper(
            playback.storyboard,
            StreamedBinaryAPIResponse,
        )
        self.storyboard_meta = to_streamed_response_wrapper(
            playback.storyboard_meta,
        )
        self.storyboard_vtt = to_streamed_response_wrapper(
            playback.storyboard_vtt,
        )
        self.thumbnail = to_custom_streamed_response_wrapper(
            playback.thumbnail,
            StreamedBinaryAPIResponse,
        )
        self.track = to_streamed_response_wrapper(
            playback.track,
        )
        self.transcript = to_streamed_response_wrapper(
            playback.transcript,
        )


class AsyncPlaybackResourceWithStreamingResponse:
    def __init__(self, playback: AsyncPlaybackResource) -> None:
        self._playback = playback

        self.animated = async_to_custom_streamed_response_wrapper(
            playback.animated,
            AsyncStreamedBinaryAPIResponse,
        )
        self.chapters = async_to_streamed_response_wrapper(
            playback.chapters,
        )
        self.hls = async_to_custom_streamed_response_wrapper(
            playback.hls,
            AsyncStreamedBinaryAPIResponse,
        )
        self.static_rendition = async_to_custom_streamed_response_wrapper(
            playback.static_rendition,
            AsyncStreamedBinaryAPIResponse,
        )
        self.storyboard = async_to_custom_streamed_response_wrapper(
            playback.storyboard,
            AsyncStreamedBinaryAPIResponse,
        )
        self.storyboard_meta = async_to_streamed_response_wrapper(
            playback.storyboard_meta,
        )
        self.storyboard_vtt = async_to_streamed_response_wrapper(
            playback.storyboard_vtt,
        )
        self.thumbnail = async_to_custom_streamed_response_wrapper(
            playback.thumbnail,
            AsyncStreamedBinaryAPIResponse,
        )
        self.track = async_to_streamed_response_wrapper(
            playback.track,
        )
        self.transcript = async_to_streamed_response_wrapper(
            playback.transcript,
        )
