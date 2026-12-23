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
from ...types.data import dimension_list_values_params, dimension_list_trace_elements_params
from ..._base_client import AsyncPaginator, make_request_options
from ...types.data.dimension_value import DimensionValue
from ...types.data.dimensions_response import DimensionsResponse

__all__ = ["DimensionsResource", "AsyncDimensionsResource"]


class DimensionsResource(SyncAPIResource):
    """Dimensions are the types of metadata that can be collected for a video view.

    Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
    """

    @cached_property
    def with_raw_response(self) -> DimensionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return DimensionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DimensionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return DimensionsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DimensionsResponse:
        """
        List all available dimensions.

        Note: This API replaces the list-filters API call.
        """
        return self._get(
            "/data/v1/dimensions" if self._client._base_url_overridden else "https://api.mux.com/data/v1/dimensions",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DimensionsResponse,
        )

    def list_trace_elements(
        self,
        dimension_id: str,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[DimensionValue]:
        """
        Lists the elements (values) for a trace dimension along with their total counts.
        This endpoint is specifically designed for trace dimensions like video_cdn_trace
        that contain arrays of values.

        Args:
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

          order_by: Value to order the results by

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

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
        if not dimension_id:
            raise ValueError(f"Expected a non-empty value for `dimension_id` but received {dimension_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/dimensions/{dimension_id}/elements", dimension_id=dimension_id),
            page=SyncBasePage[DimensionValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "limit": limit,
                        "metric_filters": metric_filters,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    dimension_list_trace_elements_params.DimensionListTraceElementsParams,
                ),
            ),
            model=DimensionValue,
        )

    def list_values(
        self,
        dimension_id: str,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[DimensionValue]:
        """
        Lists the values for a dimension along with a total count of related views.

        Note: This API replaces the list-filter-values API call.

        Args:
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

          page: Offset by this many pages, of the size of `limit`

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
        if not dimension_id:
            raise ValueError(f"Expected a non-empty value for `dimension_id` but received {dimension_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/dimensions/{dimension_id}", dimension_id=dimension_id),
            page=SyncBasePage[DimensionValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "limit": limit,
                        "metric_filters": metric_filters,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    dimension_list_values_params.DimensionListValuesParams,
                ),
            ),
            model=DimensionValue,
        )


class AsyncDimensionsResource(AsyncAPIResource):
    """Dimensions are the types of metadata that can be collected for a video view.

    Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
    """

    @cached_property
    def with_raw_response(self) -> AsyncDimensionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDimensionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDimensionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncDimensionsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DimensionsResponse:
        """
        List all available dimensions.

        Note: This API replaces the list-filters API call.
        """
        return await self._get(
            "/data/v1/dimensions" if self._client._base_url_overridden else "https://api.mux.com/data/v1/dimensions",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DimensionsResponse,
        )

    def list_trace_elements(
        self,
        dimension_id: str,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DimensionValue, AsyncBasePage[DimensionValue]]:
        """
        Lists the elements (values) for a trace dimension along with their total counts.
        This endpoint is specifically designed for trace dimensions like video_cdn_trace
        that contain arrays of values.

        Args:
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

          order_by: Value to order the results by

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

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
        if not dimension_id:
            raise ValueError(f"Expected a non-empty value for `dimension_id` but received {dimension_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/dimensions/{dimension_id}/elements", dimension_id=dimension_id),
            page=AsyncBasePage[DimensionValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "limit": limit,
                        "metric_filters": metric_filters,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    dimension_list_trace_elements_params.DimensionListTraceElementsParams,
                ),
            ),
            model=DimensionValue,
        )

    def list_values(
        self,
        dimension_id: str,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DimensionValue, AsyncBasePage[DimensionValue]]:
        """
        Lists the values for a dimension along with a total count of related views.

        Note: This API replaces the list-filter-values API call.

        Args:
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

          page: Offset by this many pages, of the size of `limit`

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
        if not dimension_id:
            raise ValueError(f"Expected a non-empty value for `dimension_id` but received {dimension_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/dimensions/{dimension_id}", dimension_id=dimension_id),
            page=AsyncBasePage[DimensionValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "limit": limit,
                        "metric_filters": metric_filters,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    dimension_list_values_params.DimensionListValuesParams,
                ),
            ),
            model=DimensionValue,
        )


class DimensionsResourceWithRawResponse:
    def __init__(self, dimensions: DimensionsResource) -> None:
        self._dimensions = dimensions

        self.list = to_raw_response_wrapper(
            dimensions.list,
        )
        self.list_trace_elements = to_raw_response_wrapper(
            dimensions.list_trace_elements,
        )
        self.list_values = to_raw_response_wrapper(
            dimensions.list_values,
        )


class AsyncDimensionsResourceWithRawResponse:
    def __init__(self, dimensions: AsyncDimensionsResource) -> None:
        self._dimensions = dimensions

        self.list = async_to_raw_response_wrapper(
            dimensions.list,
        )
        self.list_trace_elements = async_to_raw_response_wrapper(
            dimensions.list_trace_elements,
        )
        self.list_values = async_to_raw_response_wrapper(
            dimensions.list_values,
        )


class DimensionsResourceWithStreamingResponse:
    def __init__(self, dimensions: DimensionsResource) -> None:
        self._dimensions = dimensions

        self.list = to_streamed_response_wrapper(
            dimensions.list,
        )
        self.list_trace_elements = to_streamed_response_wrapper(
            dimensions.list_trace_elements,
        )
        self.list_values = to_streamed_response_wrapper(
            dimensions.list_values,
        )


class AsyncDimensionsResourceWithStreamingResponse:
    def __init__(self, dimensions: AsyncDimensionsResource) -> None:
        self._dimensions = dimensions

        self.list = async_to_streamed_response_wrapper(
            dimensions.list,
        )
        self.list_trace_elements = async_to_streamed_response_wrapper(
            dimensions.list_trace_elements,
        )
        self.list_values = async_to_streamed_response_wrapper(
            dimensions.list_values,
        )
