# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncBasePage, AsyncBasePage
from ...types.data import video_view_list_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.data.abridged_video_view import AbridgedVideoView
from ...types.data.video_view_response import VideoViewResponse

__all__ = ["VideoViewsResource", "AsyncVideoViewsResource"]


class VideoViewsResource(SyncAPIResource):
    """An individual video view tracked by Mux Data.

    For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
    """

    @cached_property
    def with_raw_response(self) -> VideoViewsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return VideoViewsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VideoViewsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return VideoViewsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        video_view_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoViewResponse:
        """
        Returns the details of a video view.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not video_view_id:
            raise ValueError(f"Expected a non-empty value for `video_view_id` but received {video_view_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/video-views/{video_view_id}", video_view_id=video_view_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VideoViewResponse,
        )

    def list(
        self,
        *,
        error_id: int | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        viewer_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[AbridgedVideoView]:
        """
        Returns a list of video views which match the filters and have a `view_end`
        within the specified timeframe.

        Args:
          error_id: Filter video views by the provided error ID (as returned in the error_type_id
              field in the list video views endpoint). If you provide any as the error ID,
              this will filter the results to those with any error.

          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              **Basic filtering:**

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value

              **For trace dimensions (like video_cdn_trace):**

              - `filters[]=+dimension:value` - Include rows where trace contains value
              - `filters[]=-dimension:value` - Exclude rows where trace contains value
              - `filters[]=dimension:[value1,value2]` - Exact trace match

              **Examples:**

              - `filters[]=country:US` - US views only
              - `filters[]=+video_cdn_trace:fastly` - Views using Fastly CDN

          limit: Number of items to include in the response

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          viewer_id: Viewer ID to filter results by. This value may be provided by the integration,
              or may be created by Mux.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/data/v1/video-views" if self._client._base_url_overridden else "https://api.mux.com/data/v1/video-views",
            page=SyncBasePage[AbridgedVideoView],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "error_id": error_id,
                        "filters": filters,
                        "limit": limit,
                        "metric_filters": metric_filters,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                        "viewer_id": viewer_id,
                    },
                    video_view_list_params.VideoViewListParams,
                ),
            ),
            model=AbridgedVideoView,
        )


class AsyncVideoViewsResource(AsyncAPIResource):
    """An individual video view tracked by Mux Data.

    For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
    """

    @cached_property
    def with_raw_response(self) -> AsyncVideoViewsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVideoViewsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVideoViewsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncVideoViewsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        video_view_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoViewResponse:
        """
        Returns the details of a video view.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not video_view_id:
            raise ValueError(f"Expected a non-empty value for `video_view_id` but received {video_view_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/video-views/{video_view_id}", video_view_id=video_view_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VideoViewResponse,
        )

    def list(
        self,
        *,
        error_id: int | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        viewer_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AbridgedVideoView, AsyncBasePage[AbridgedVideoView]]:
        """
        Returns a list of video views which match the filters and have a `view_end`
        within the specified timeframe.

        Args:
          error_id: Filter video views by the provided error ID (as returned in the error_type_id
              field in the list video views endpoint). If you provide any as the error ID,
              this will filter the results to those with any error.

          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              **Basic filtering:**

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value

              **For trace dimensions (like video_cdn_trace):**

              - `filters[]=+dimension:value` - Include rows where trace contains value
              - `filters[]=-dimension:value` - Exclude rows where trace contains value
              - `filters[]=dimension:[value1,value2]` - Exact trace match

              **Examples:**

              - `filters[]=country:US` - US views only
              - `filters[]=+video_cdn_trace:fastly` - Views using Fastly CDN

          limit: Number of items to include in the response

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          viewer_id: Viewer ID to filter results by. This value may be provided by the integration,
              or may be created by Mux.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/data/v1/video-views" if self._client._base_url_overridden else "https://api.mux.com/data/v1/video-views",
            page=AsyncBasePage[AbridgedVideoView],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "error_id": error_id,
                        "filters": filters,
                        "limit": limit,
                        "metric_filters": metric_filters,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                        "viewer_id": viewer_id,
                    },
                    video_view_list_params.VideoViewListParams,
                ),
            ),
            model=AbridgedVideoView,
        )


class VideoViewsResourceWithRawResponse:
    def __init__(self, video_views: VideoViewsResource) -> None:
        self._video_views = video_views

        self.retrieve = to_raw_response_wrapper(
            video_views.retrieve,
        )
        self.list = to_raw_response_wrapper(
            video_views.list,
        )


class AsyncVideoViewsResourceWithRawResponse:
    def __init__(self, video_views: AsyncVideoViewsResource) -> None:
        self._video_views = video_views

        self.retrieve = async_to_raw_response_wrapper(
            video_views.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            video_views.list,
        )


class VideoViewsResourceWithStreamingResponse:
    def __init__(self, video_views: VideoViewsResource) -> None:
        self._video_views = video_views

        self.retrieve = to_streamed_response_wrapper(
            video_views.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            video_views.list,
        )


class AsyncVideoViewsResourceWithStreamingResponse:
    def __init__(self, video_views: AsyncVideoViewsResource) -> None:
        self._video_views = video_views

        self.retrieve = async_to_streamed_response_wrapper(
            video_views.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            video_views.list,
        )
