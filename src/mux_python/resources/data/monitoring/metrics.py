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
from ....types.data.monitoring import (
    metric_get_breakdown_params,
    metric_get_timeseries_params,
    metric_get_breakdown_timeseries_params,
    metric_get_histogram_timeseries_params,
)
from ....types.data.monitoring.metric_list_response import MetricListResponse
from ....types.data.monitoring.metric_get_breakdown_response import MetricGetBreakdownResponse
from ....types.data.monitoring.metric_get_timeseries_response import MetricGetTimeseriesResponse
from ....types.data.monitoring.metric_get_breakdown_timeseries_response import MetricGetBreakdownTimeseriesResponse
from ....types.data.monitoring.metric_get_histogram_timeseries_response import MetricGetHistogramTimeseriesResponse

__all__ = ["MetricsResource", "AsyncMetricsResource"]


class MetricsResource(SyncAPIResource):
    """
    Monitoring metrics are used for operational monitoring of a video platform.
    The metrics are aggregated in five second intervals, across the views that
    are currently being watched. The real-time metrics' timeline, breakdown,
    and histogram representations are available via the APIs.

    Monitoring metrics are similar but not directly comparable to the historical
    metrics in the Metrics APIs. These metrics are aggregated to provide the most
    operational detail possible used for resolving operational issues.
    Mux Data Monitoring metrics are available to Mux Data customers on a Media plan.
    """

    @cached_property
    def with_raw_response(self) -> MetricsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return MetricsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MetricsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return MetricsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricListResponse:
        """Lists available monitoring metrics."""
        return self._get(
            "/data/v1/monitoring/metrics"
            if self._client._base_url_overridden
            else "https://api.mux.com/data/v1/monitoring/metrics",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricListResponse,
        )

    def get_breakdown(
        self,
        monitoring_metric_id: Literal[
            "current-concurrent-viewers",
            "current-rebuffering-percentage",
            "exits-before-video-start",
            "playback-failure-percentage",
            "current-average-bitrate",
            "video-startup-failure-percentage",
        ],
        *,
        dimension: Literal[
            "asn",
            "cdn",
            "country",
            "operating_system",
            "player_name",
            "region",
            "stream_type",
            "sub_property_id",
            "video_series",
            "video_title",
            "view_has_ad",
        ]
        | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timestamp: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetBreakdownResponse:
        """
        Gets breakdown information for a specific dimension and metric along with the
        number of concurrent viewers and negative impact score.

        Args:
          dimension: Dimension the specified value belongs to

          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          order_by: Value to order the results by

          order_direction: Sort order.

          timestamp: Timestamp to limit results by. This value must be provided as a unix timestamp.
              Defaults to the current unix timestamp.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_metric_id` but received {monitoring_metric_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_metric_id}/breakdown",
                monitoring_metric_id=monitoring_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "dimension": dimension,
                        "filters": filters,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "timestamp": timestamp,
                    },
                    metric_get_breakdown_params.MetricGetBreakdownParams,
                ),
            ),
            cast_to=MetricGetBreakdownResponse,
        )

    def get_breakdown_timeseries(
        self,
        monitoring_metric_id: Literal[
            "current-concurrent-viewers",
            "current-rebuffering-percentage",
            "exits-before-video-start",
            "playback-failure-percentage",
            "current-average-bitrate",
            "video-startup-failure-percentage",
        ],
        *,
        dimension: Literal[
            "asn",
            "cdn",
            "country",
            "operating_system",
            "player_name",
            "region",
            "stream_type",
            "sub_property_id",
            "video_series",
            "video_title",
            "view_has_ad",
        ]
        | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetBreakdownTimeseriesResponse:
        """
        Gets timeseries of breakdown information for a specific dimension and metric.
        Each datapoint in the response represents 5 seconds worth of data.

        Args:
          dimension: Dimension the specified value belongs to

          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          limit: Number of items to include in each timestamp's `value` list.

              The default is 10, and the maximum is 100.

          order_by: Value to order the results by

          order_direction: Sort order.

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              The default for this is the last 60 seconds of available data. Timeframes larger
              than 10 minutes are not allowed, and must be within the last 24 hours.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_metric_id` but received {monitoring_metric_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_metric_id}/breakdown-timeseries",
                monitoring_metric_id=monitoring_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "dimension": dimension,
                        "filters": filters,
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    metric_get_breakdown_timeseries_params.MetricGetBreakdownTimeseriesParams,
                ),
            ),
            cast_to=MetricGetBreakdownTimeseriesResponse,
        )

    def get_histogram_timeseries(
        self,
        monitoring_histogram_metric_id: Literal["video-startup-time"],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetHistogramTimeseriesResponse:
        """
        Gets histogram timeseries information for a specific metric.

        Args:
          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_histogram_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_histogram_metric_id` but received {monitoring_histogram_metric_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_histogram_metric_id}/histogram-timeseries",
                monitoring_histogram_metric_id=monitoring_histogram_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"filters": filters}, metric_get_histogram_timeseries_params.MetricGetHistogramTimeseriesParams
                ),
            ),
            cast_to=MetricGetHistogramTimeseriesResponse,
        )

    def get_timeseries(
        self,
        monitoring_metric_id: Literal[
            "current-concurrent-viewers",
            "current-rebuffering-percentage",
            "exits-before-video-start",
            "playback-failure-percentage",
            "current-average-bitrate",
            "video-startup-failure-percentage",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        timestamp: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetTimeseriesResponse:
        """
        Gets Time series information for a specific metric along with the number of
        concurrent viewers.

        Args:
          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          timestamp: Timestamp to use as the start of the timeseries data. This value must be
              provided as a unix timestamp. Defaults to 30 minutes ago.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_metric_id` but received {monitoring_metric_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_metric_id}/timeseries",
                monitoring_metric_id=monitoring_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "timestamp": timestamp,
                    },
                    metric_get_timeseries_params.MetricGetTimeseriesParams,
                ),
            ),
            cast_to=MetricGetTimeseriesResponse,
        )


class AsyncMetricsResource(AsyncAPIResource):
    """
    Monitoring metrics are used for operational monitoring of a video platform.
    The metrics are aggregated in five second intervals, across the views that
    are currently being watched. The real-time metrics' timeline, breakdown,
    and histogram representations are available via the APIs.

    Monitoring metrics are similar but not directly comparable to the historical
    metrics in the Metrics APIs. These metrics are aggregated to provide the most
    operational detail possible used for resolving operational issues.
    Mux Data Monitoring metrics are available to Mux Data customers on a Media plan.
    """

    @cached_property
    def with_raw_response(self) -> AsyncMetricsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMetricsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMetricsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncMetricsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricListResponse:
        """Lists available monitoring metrics."""
        return await self._get(
            "/data/v1/monitoring/metrics"
            if self._client._base_url_overridden
            else "https://api.mux.com/data/v1/monitoring/metrics",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MetricListResponse,
        )

    async def get_breakdown(
        self,
        monitoring_metric_id: Literal[
            "current-concurrent-viewers",
            "current-rebuffering-percentage",
            "exits-before-video-start",
            "playback-failure-percentage",
            "current-average-bitrate",
            "video-startup-failure-percentage",
        ],
        *,
        dimension: Literal[
            "asn",
            "cdn",
            "country",
            "operating_system",
            "player_name",
            "region",
            "stream_type",
            "sub_property_id",
            "video_series",
            "video_title",
            "view_has_ad",
        ]
        | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timestamp: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetBreakdownResponse:
        """
        Gets breakdown information for a specific dimension and metric along with the
        number of concurrent viewers and negative impact score.

        Args:
          dimension: Dimension the specified value belongs to

          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          order_by: Value to order the results by

          order_direction: Sort order.

          timestamp: Timestamp to limit results by. This value must be provided as a unix timestamp.
              Defaults to the current unix timestamp.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_metric_id` but received {monitoring_metric_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_metric_id}/breakdown",
                monitoring_metric_id=monitoring_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "dimension": dimension,
                        "filters": filters,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "timestamp": timestamp,
                    },
                    metric_get_breakdown_params.MetricGetBreakdownParams,
                ),
            ),
            cast_to=MetricGetBreakdownResponse,
        )

    async def get_breakdown_timeseries(
        self,
        monitoring_metric_id: Literal[
            "current-concurrent-viewers",
            "current-rebuffering-percentage",
            "exits-before-video-start",
            "playback-failure-percentage",
            "current-average-bitrate",
            "video-startup-failure-percentage",
        ],
        *,
        dimension: Literal[
            "asn",
            "cdn",
            "country",
            "operating_system",
            "player_name",
            "region",
            "stream_type",
            "sub_property_id",
            "video_series",
            "video_title",
            "view_has_ad",
        ]
        | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["negative_impact", "value", "views", "field"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetBreakdownTimeseriesResponse:
        """
        Gets timeseries of breakdown information for a specific dimension and metric.
        Each datapoint in the response represents 5 seconds worth of data.

        Args:
          dimension: Dimension the specified value belongs to

          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          limit: Number of items to include in each timestamp's `value` list.

              The default is 10, and the maximum is 100.

          order_by: Value to order the results by

          order_direction: Sort order.

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              The default for this is the last 60 seconds of available data. Timeframes larger
              than 10 minutes are not allowed, and must be within the last 24 hours.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_metric_id` but received {monitoring_metric_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_metric_id}/breakdown-timeseries",
                monitoring_metric_id=monitoring_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "dimension": dimension,
                        "filters": filters,
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    metric_get_breakdown_timeseries_params.MetricGetBreakdownTimeseriesParams,
                ),
            ),
            cast_to=MetricGetBreakdownTimeseriesResponse,
        )

    async def get_histogram_timeseries(
        self,
        monitoring_histogram_metric_id: Literal["video-startup-time"],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetHistogramTimeseriesResponse:
        """
        Gets histogram timeseries information for a specific metric.

        Args:
          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_histogram_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_histogram_metric_id` but received {monitoring_histogram_metric_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_histogram_metric_id}/histogram-timeseries",
                monitoring_histogram_metric_id=monitoring_histogram_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"filters": filters}, metric_get_histogram_timeseries_params.MetricGetHistogramTimeseriesParams
                ),
            ),
            cast_to=MetricGetHistogramTimeseriesResponse,
        )

    async def get_timeseries(
        self,
        monitoring_metric_id: Literal[
            "current-concurrent-viewers",
            "current-rebuffering-percentage",
            "exits-before-video-start",
            "playback-failure-percentage",
            "current-average-bitrate",
            "video-startup-failure-percentage",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        timestamp: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricGetTimeseriesResponse:
        """
        Gets Time series information for a specific metric along with the number of
        concurrent viewers.

        Args:
          filters: Limit the results to rows that match conditions from provided key:value pairs.
              Must be provided as an array query string parameter.

              To exclude rows that match a certain condition, prepend a `!` character to the
              dimension.

              Possible filter names are the same as returned by the List Monitoring Dimensions
              endpoint.

              Example:

              - `filters[]=operating_system:windows&filters[]=!country:US`

          timestamp: Timestamp to use as the start of the timeseries data. This value must be
              provided as a unix timestamp. Defaults to 30 minutes ago.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not monitoring_metric_id:
            raise ValueError(
                f"Expected a non-empty value for `monitoring_metric_id` but received {monitoring_metric_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/monitoring/metrics/{monitoring_metric_id}/timeseries",
                monitoring_metric_id=monitoring_metric_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "filters": filters,
                        "timestamp": timestamp,
                    },
                    metric_get_timeseries_params.MetricGetTimeseriesParams,
                ),
            ),
            cast_to=MetricGetTimeseriesResponse,
        )


class MetricsResourceWithRawResponse:
    def __init__(self, metrics: MetricsResource) -> None:
        self._metrics = metrics

        self.list = to_raw_response_wrapper(
            metrics.list,
        )
        self.get_breakdown = to_raw_response_wrapper(
            metrics.get_breakdown,
        )
        self.get_breakdown_timeseries = to_raw_response_wrapper(
            metrics.get_breakdown_timeseries,
        )
        self.get_histogram_timeseries = to_raw_response_wrapper(
            metrics.get_histogram_timeseries,
        )
        self.get_timeseries = to_raw_response_wrapper(
            metrics.get_timeseries,
        )


class AsyncMetricsResourceWithRawResponse:
    def __init__(self, metrics: AsyncMetricsResource) -> None:
        self._metrics = metrics

        self.list = async_to_raw_response_wrapper(
            metrics.list,
        )
        self.get_breakdown = async_to_raw_response_wrapper(
            metrics.get_breakdown,
        )
        self.get_breakdown_timeseries = async_to_raw_response_wrapper(
            metrics.get_breakdown_timeseries,
        )
        self.get_histogram_timeseries = async_to_raw_response_wrapper(
            metrics.get_histogram_timeseries,
        )
        self.get_timeseries = async_to_raw_response_wrapper(
            metrics.get_timeseries,
        )


class MetricsResourceWithStreamingResponse:
    def __init__(self, metrics: MetricsResource) -> None:
        self._metrics = metrics

        self.list = to_streamed_response_wrapper(
            metrics.list,
        )
        self.get_breakdown = to_streamed_response_wrapper(
            metrics.get_breakdown,
        )
        self.get_breakdown_timeseries = to_streamed_response_wrapper(
            metrics.get_breakdown_timeseries,
        )
        self.get_histogram_timeseries = to_streamed_response_wrapper(
            metrics.get_histogram_timeseries,
        )
        self.get_timeseries = to_streamed_response_wrapper(
            metrics.get_timeseries,
        )


class AsyncMetricsResourceWithStreamingResponse:
    def __init__(self, metrics: AsyncMetricsResource) -> None:
        self._metrics = metrics

        self.list = async_to_streamed_response_wrapper(
            metrics.list,
        )
        self.get_breakdown = async_to_streamed_response_wrapper(
            metrics.get_breakdown,
        )
        self.get_breakdown_timeseries = async_to_streamed_response_wrapper(
            metrics.get_breakdown_timeseries,
        )
        self.get_histogram_timeseries = async_to_streamed_response_wrapper(
            metrics.get_histogram_timeseries,
        )
        self.get_timeseries = async_to_streamed_response_wrapper(
            metrics.get_timeseries,
        )
