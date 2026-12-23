# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from .metrics import (
    MetricsResource,
    AsyncMetricsResource,
    MetricsResourceWithRawResponse,
    AsyncMetricsResourceWithRawResponse,
    MetricsResourceWithStreamingResponse,
    AsyncMetricsResourceWithStreamingResponse,
)
from ...._types import Body, Query, Headers, NotGiven, not_given
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.data.monitoring_list_dimensions_response import MonitoringListDimensionsResponse

__all__ = ["MonitoringResource", "AsyncMonitoringResource"]


class MonitoringResource(SyncAPIResource):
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
    def metrics(self) -> MetricsResource:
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
        return MetricsResource(self._client)

    @cached_property
    def with_raw_response(self) -> MonitoringResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return MonitoringResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MonitoringResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return MonitoringResourceWithStreamingResponse(self)

    def list_dimensions(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MonitoringListDimensionsResponse:
        """Lists available monitoring dimensions."""
        return self._get(
            "/data/v1/monitoring/dimensions"
            if self._client._base_url_overridden
            else "https://api.mux.com/data/v1/monitoring/dimensions",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MonitoringListDimensionsResponse,
        )


class AsyncMonitoringResource(AsyncAPIResource):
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
    def metrics(self) -> AsyncMetricsResource:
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
        return AsyncMetricsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncMonitoringResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMonitoringResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMonitoringResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncMonitoringResourceWithStreamingResponse(self)

    async def list_dimensions(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MonitoringListDimensionsResponse:
        """Lists available monitoring dimensions."""
        return await self._get(
            "/data/v1/monitoring/dimensions"
            if self._client._base_url_overridden
            else "https://api.mux.com/data/v1/monitoring/dimensions",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MonitoringListDimensionsResponse,
        )


class MonitoringResourceWithRawResponse:
    def __init__(self, monitoring: MonitoringResource) -> None:
        self._monitoring = monitoring

        self.list_dimensions = to_raw_response_wrapper(
            monitoring.list_dimensions,
        )

    @cached_property
    def metrics(self) -> MetricsResourceWithRawResponse:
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
        return MetricsResourceWithRawResponse(self._monitoring.metrics)


class AsyncMonitoringResourceWithRawResponse:
    def __init__(self, monitoring: AsyncMonitoringResource) -> None:
        self._monitoring = monitoring

        self.list_dimensions = async_to_raw_response_wrapper(
            monitoring.list_dimensions,
        )

    @cached_property
    def metrics(self) -> AsyncMetricsResourceWithRawResponse:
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
        return AsyncMetricsResourceWithRawResponse(self._monitoring.metrics)


class MonitoringResourceWithStreamingResponse:
    def __init__(self, monitoring: MonitoringResource) -> None:
        self._monitoring = monitoring

        self.list_dimensions = to_streamed_response_wrapper(
            monitoring.list_dimensions,
        )

    @cached_property
    def metrics(self) -> MetricsResourceWithStreamingResponse:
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
        return MetricsResourceWithStreamingResponse(self._monitoring.metrics)


class AsyncMonitoringResourceWithStreamingResponse:
    def __init__(self, monitoring: AsyncMonitoringResource) -> None:
        self._monitoring = monitoring

        self.list_dimensions = async_to_streamed_response_wrapper(
            monitoring.list_dimensions,
        )

    @cached_property
    def metrics(self) -> AsyncMetricsResourceWithStreamingResponse:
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
        return AsyncMetricsResourceWithStreamingResponse(self._monitoring.metrics)
