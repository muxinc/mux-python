# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.data.engagement import video_heatmap_params, video_hotspots_params
from ....types.data.engagement.video_heatmap_response import VideoHeatmapResponse
from ....types.data.engagement.video_hotspots_response import VideoHotspotsResponse

__all__ = ["VideosResource", "AsyncVideosResource"]


class VideosResource(SyncAPIResource):
    """
    Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
    """

    @cached_property
    def with_raw_response(self) -> VideosResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return VideosResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VideosResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return VideosResourceWithStreamingResponse(self)

    def heatmap(
        self,
        video_id: str,
        *,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoHeatmapResponse:
        """Returns the engagement heatmap for a video.

        The heatmap is an array of
        per-bucket engagement values across the content timeline, where the number of
        buckets scales with the content duration. Each value represents how engaged
        viewers were with that portion of the content.

        Args:
          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not video_id:
            raise ValueError(f"Expected a non-empty value for `video_id` but received {video_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/engagement/videos/{video_id}/heatmap", video_id=video_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"timeframe": timeframe}, video_heatmap_params.VideoHeatmapParams),
            ),
            cast_to=VideoHeatmapResponse,
        )

    def hotspots(
        self,
        video_id: str,
        *,
        limit: int | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoHotspotsResponse:
        """Returns the engagement hotspots for a video.

        Hotspots are the most or least
        engaging moments of the content, each described by a start and end time (in
        milliseconds) and a score between 0 and 1. Set `order_direction` to `asc` to
        return the least engaging moments (cold spots).

        Args:
          limit: Maximum number of hotspots to return. If omitted, all hotspots are returned.

          order_direction: Sort order.

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not video_id:
            raise ValueError(f"Expected a non-empty value for `video_id` but received {video_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/engagement/videos/{video_id}/hotspots", video_id=video_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    video_hotspots_params.VideoHotspotsParams,
                ),
            ),
            cast_to=VideoHotspotsResponse,
        )


class AsyncVideosResource(AsyncAPIResource):
    """
    Engagement metrics are a subset of historical metrics that describe how viewers watch a specific asset, video, or playback ID across the duration of the content.
    """

    @cached_property
    def with_raw_response(self) -> AsyncVideosResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVideosResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVideosResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncVideosResourceWithStreamingResponse(self)

    async def heatmap(
        self,
        video_id: str,
        *,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoHeatmapResponse:
        """Returns the engagement heatmap for a video.

        The heatmap is an array of
        per-bucket engagement values across the content timeline, where the number of
        buckets scales with the content duration. Each value represents how engaged
        viewers were with that portion of the content.

        Args:
          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not video_id:
            raise ValueError(f"Expected a non-empty value for `video_id` but received {video_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/engagement/videos/{video_id}/heatmap", video_id=video_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"timeframe": timeframe}, video_heatmap_params.VideoHeatmapParams),
            ),
            cast_to=VideoHeatmapResponse,
        )

    async def hotspots(
        self,
        video_id: str,
        *,
        limit: int | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoHotspotsResponse:
        """Returns the engagement hotspots for a video.

        Hotspots are the most or least
        engaging moments of the content, each described by a start and end time (in
        milliseconds) and a score between 0 and 1. Set `order_direction` to `asc` to
        return the least engaging moments (cold spots).

        Args:
          limit: Maximum number of hotspots to return. If omitted, all hotspots are returned.

          order_direction: Sort order.

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not video_id:
            raise ValueError(f"Expected a non-empty value for `video_id` but received {video_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/engagement/videos/{video_id}/hotspots", video_id=video_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    video_hotspots_params.VideoHotspotsParams,
                ),
            ),
            cast_to=VideoHotspotsResponse,
        )


class VideosResourceWithRawResponse:
    def __init__(self, videos: VideosResource) -> None:
        self._videos = videos

        self.heatmap = to_raw_response_wrapper(
            videos.heatmap,
        )
        self.hotspots = to_raw_response_wrapper(
            videos.hotspots,
        )


class AsyncVideosResourceWithRawResponse:
    def __init__(self, videos: AsyncVideosResource) -> None:
        self._videos = videos

        self.heatmap = async_to_raw_response_wrapper(
            videos.heatmap,
        )
        self.hotspots = async_to_raw_response_wrapper(
            videos.hotspots,
        )


class VideosResourceWithStreamingResponse:
    def __init__(self, videos: VideosResource) -> None:
        self._videos = videos

        self.heatmap = to_streamed_response_wrapper(
            videos.heatmap,
        )
        self.hotspots = to_streamed_response_wrapper(
            videos.hotspots,
        )


class AsyncVideosResourceWithStreamingResponse:
    def __init__(self, videos: AsyncVideosResource) -> None:
        self._videos = videos

        self.heatmap = async_to_streamed_response_wrapper(
            videos.heatmap,
        )
        self.hotspots = async_to_streamed_response_wrapper(
            videos.hotspots,
        )
