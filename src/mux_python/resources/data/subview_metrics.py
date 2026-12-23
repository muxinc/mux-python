# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncBasePage, AsyncBasePage
from ...types.data import (
    subview_metric_get_overall_values_params,
    subview_metric_list_breakdown_values_params,
    subview_metric_list_dimension_values_params,
    subview_metric_list_comparison_values_params,
    subview_metric_get_breakdown_timeseries_params,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.data.subview_breakdown_value import SubviewBreakdownValue
from ...types.data.subview_dimension_value import SubviewDimensionValue
from ...types.data.subview_dimensions_response import SubviewDimensionsResponse
from ...types.data.subview_overall_values_response import SubviewOverallValuesResponse
from ...types.data.subview_comparison_values_response import SubviewComparisonValuesResponse
from ...types.data.subview_breakdown_timeseries_response import SubviewBreakdownTimeseriesResponse

__all__ = ["SubviewMetricsResource", "AsyncSubviewMetricsResource"]


class SubviewMetricsResource(SyncAPIResource):
    """
    A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

    Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
    """

    @cached_property
    def with_raw_response(self) -> SubviewMetricsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return SubviewMetricsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SubviewMetricsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return SubviewMetricsResourceWithStreamingResponse(self)

    def get_breakdown_timeseries(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        breakdown_value_limit: int | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: List[
            Literal[
                "video_source_bitrate",
                "video_source_width",
                "video_source_height",
                "video_source_fps",
                "video_source_codec",
                "video_source_rendition_name",
            ]
        ]
        | Omit = omit,
        time_granularity: Literal["hour", "day"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewBreakdownTimeseriesResponse:
        """
        Returns the metric value broken down by subview attributes over time, bucketed
        by the requested time granularity. Powers stacked bar chart visualizations.

        Buckets the data pipeline has not yet finalized are omitted from `data`
        entirely, rather than zero-filled. Check each entry's `status` and the
        response's `meta.complete_through` to tell a genuinely-empty bucket apart from
        one that's still incomplete.

        Args:
          breakdown_value_limit: Number of breakdown rows to include per selected dimension value.

          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          group_by: Subview attributes to group the results by. Must be provided as an array query
              string parameter. Currently only supported for the `rendition` subview type, as
              any combination of the 6 enum values below.

              If omitted, defaults to grouping by every attribute available for the subview
              type.

          time_granularity: Time bucket size for the timeseries.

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/breakdown-timeseries",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "breakdown_value_limit": breakdown_value_limit,
                        "filters": filters,
                        "group_by": group_by,
                        "time_granularity": time_granularity,
                        "timeframe": timeframe,
                    },
                    subview_metric_get_breakdown_timeseries_params.SubviewMetricGetBreakdownTimeseriesParams,
                ),
            ),
            cast_to=SubviewBreakdownTimeseriesResponse,
        )

    def get_overall_values(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewOverallValuesResponse:
        """
        Returns the total subview metric value across all views matching the given
        filters and timeframe.

        Args:
          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/overall",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "timeframe": timeframe,
                    },
                    subview_metric_get_overall_values_params.SubviewMetricGetOverallValuesParams,
                ),
            ),
            cast_to=SubviewOverallValuesResponse,
        )

    def list_breakdown_values(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: List[
            Literal[
                "video_source_bitrate",
                "video_source_width",
                "video_source_height",
                "video_source_fps",
                "video_source_codec",
                "video_source_rendition_name",
            ]
        ]
        | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[SubviewBreakdownValue]:
        """
        Returns the metric value broken down by subview attributes, with each row's
        percentage of the total. By default, groups by all of the subview type's
        attributes (for example, every rendition attribute for `rendition` subviews) —
        use `group_by[]` to select a subset.

        Args:
          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          group_by: Subview attributes to group the results by. Must be provided as an array query
              string parameter. Currently only supported for the `rendition` subview type, as
              any combination of the 6 enum values below.

              If omitted, defaults to grouping by every attribute available for the subview
              type.

          limit: Number of breakdown rows to include in the response.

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/breakdown",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            page=SyncBasePage[SubviewBreakdownValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "group_by": group_by,
                        "limit": limit,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    subview_metric_list_breakdown_values_params.SubviewMetricListBreakdownValuesParams,
                ),
            ),
            model=SubviewBreakdownValue,
        )

    def list_comparison_values(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        dimension: str,
        values: SequenceNotStr[str],
        breakdown_value_limit: int | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: List[
            Literal[
                "video_source_bitrate",
                "video_source_width",
                "video_source_height",
                "video_source_fps",
                "video_source_codec",
                "video_source_rendition_name",
            ]
        ]
        | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewComparisonValuesResponse:
        """
        Returns the metric value broken down by subview attributes, for each of up to 4
        selected values of a given dimension. Powers side-by-side comparisons across
        dimension values (for example, comparing the rendition breakdown for the US vs.
        India).

        Args:
          dimension: Name of the dimension to compare across. See the List Subview Dimensions
              endpoint for the valid values for a given subview type.

          values: The dimension values to compare, up to 4. Must be provided as an array query
              string parameter. Use `__empty__` to select subviews where the dimension has no
              value.

              Example: `values[]=US&values[]=FR`

          breakdown_value_limit: Number of breakdown rows to include per selected dimension value.

          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          group_by: Subview attributes to group the results by. Must be provided as an array query
              string parameter. Currently only supported for the `rendition` subview type, as
              any combination of the 6 enum values below.

              If omitted, defaults to grouping by every attribute available for the subview
              type.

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/comparison",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "dimension": dimension,
                        "values": values,
                        "breakdown_value_limit": breakdown_value_limit,
                        "filters": filters,
                        "group_by": group_by,
                        "timeframe": timeframe,
                    },
                    subview_metric_list_comparison_values_params.SubviewMetricListComparisonValuesParams,
                ),
            ),
            cast_to=SubviewComparisonValuesResponse,
        )

    def list_dimension_values(
        self,
        subview_type: Literal["rendition", "playback_mode"],
        dimension_name: str,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["playing_time", "value"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        query: str | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[SubviewDimensionValue]:
        """
        Returns the distinct values for a dimension, each annotated with the total
        playing time across all matching values. Sorted by playing time descending by
        default.

        Args:
          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          limit: Number of items to include in the response.

          order_by: Value to order the results by.

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          query: Only return dimension values containing this substring.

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
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        if not dimension_name:
            raise ValueError(f"Expected a non-empty value for `dimension_name` but received {dimension_name!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{subview_type}/dimensions/{dimension_name}",
                subview_type=subview_type,
                dimension_name=dimension_name,
            ),
            page=SyncBasePage[SubviewDimensionValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "query": query,
                        "timeframe": timeframe,
                    },
                    subview_metric_list_dimension_values_params.SubviewMetricListDimensionValuesParams,
                ),
            ),
            model=SubviewDimensionValue,
        )

    def list_dimensions(
        self,
        subview_type: Literal["rendition", "playback_mode"],
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewDimensionsResponse:
        """
        Lists the dimensions available for filtering and breaking down subview metrics
        for the given subview type. `view` dimensions describe the parent video view;
        `subview` dimensions are specific to the subview type itself (for example,
        rendition attributes for `rendition` subviews).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/subview-metrics/{subview_type}/dimensions", subview_type=subview_type),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SubviewDimensionsResponse,
        )


class AsyncSubviewMetricsResource(AsyncAPIResource):
    """
    A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

    Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSubviewMetricsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSubviewMetricsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSubviewMetricsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncSubviewMetricsResourceWithStreamingResponse(self)

    async def get_breakdown_timeseries(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        breakdown_value_limit: int | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: List[
            Literal[
                "video_source_bitrate",
                "video_source_width",
                "video_source_height",
                "video_source_fps",
                "video_source_codec",
                "video_source_rendition_name",
            ]
        ]
        | Omit = omit,
        time_granularity: Literal["hour", "day"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewBreakdownTimeseriesResponse:
        """
        Returns the metric value broken down by subview attributes over time, bucketed
        by the requested time granularity. Powers stacked bar chart visualizations.

        Buckets the data pipeline has not yet finalized are omitted from `data`
        entirely, rather than zero-filled. Check each entry's `status` and the
        response's `meta.complete_through` to tell a genuinely-empty bucket apart from
        one that's still incomplete.

        Args:
          breakdown_value_limit: Number of breakdown rows to include per selected dimension value.

          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          group_by: Subview attributes to group the results by. Must be provided as an array query
              string parameter. Currently only supported for the `rendition` subview type, as
              any combination of the 6 enum values below.

              If omitted, defaults to grouping by every attribute available for the subview
              type.

          time_granularity: Time bucket size for the timeseries.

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/breakdown-timeseries",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "breakdown_value_limit": breakdown_value_limit,
                        "filters": filters,
                        "group_by": group_by,
                        "time_granularity": time_granularity,
                        "timeframe": timeframe,
                    },
                    subview_metric_get_breakdown_timeseries_params.SubviewMetricGetBreakdownTimeseriesParams,
                ),
            ),
            cast_to=SubviewBreakdownTimeseriesResponse,
        )

    async def get_overall_values(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewOverallValuesResponse:
        """
        Returns the total subview metric value across all views matching the given
        filters and timeframe.

        Args:
          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/overall",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "filters": filters,
                        "timeframe": timeframe,
                    },
                    subview_metric_get_overall_values_params.SubviewMetricGetOverallValuesParams,
                ),
            ),
            cast_to=SubviewOverallValuesResponse,
        )

    def list_breakdown_values(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: List[
            Literal[
                "video_source_bitrate",
                "video_source_width",
                "video_source_height",
                "video_source_fps",
                "video_source_codec",
                "video_source_rendition_name",
            ]
        ]
        | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SubviewBreakdownValue, AsyncBasePage[SubviewBreakdownValue]]:
        """
        Returns the metric value broken down by subview attributes, with each row's
        percentage of the total. By default, groups by all of the subview type's
        attributes (for example, every rendition attribute for `rendition` subviews) —
        use `group_by[]` to select a subset.

        Args:
          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          group_by: Subview attributes to group the results by. Must be provided as an array query
              string parameter. Currently only supported for the `rendition` subview type, as
              any combination of the 6 enum values below.

              If omitted, defaults to grouping by every attribute available for the subview
              type.

          limit: Number of breakdown rows to include in the response.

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/breakdown",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            page=AsyncBasePage[SubviewBreakdownValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "group_by": group_by,
                        "limit": limit,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    subview_metric_list_breakdown_values_params.SubviewMetricListBreakdownValuesParams,
                ),
            ),
            model=SubviewBreakdownValue,
        )

    async def list_comparison_values(
        self,
        metric_id: Literal["playing_time"],
        subview_type: Literal["rendition", "playback_mode"],
        *,
        dimension: str,
        values: SequenceNotStr[str],
        breakdown_value_limit: int | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: List[
            Literal[
                "video_source_bitrate",
                "video_source_width",
                "video_source_height",
                "video_source_fps",
                "video_source_codec",
                "video_source_rendition_name",
            ]
        ]
        | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewComparisonValuesResponse:
        """
        Returns the metric value broken down by subview attributes, for each of up to 4
        selected values of a given dimension. Powers side-by-side comparisons across
        dimension values (for example, comparing the rendition breakdown for the US vs.
        India).

        Args:
          dimension: Name of the dimension to compare across. See the List Subview Dimensions
              endpoint for the valid values for a given subview type.

          values: The dimension values to compare, up to 4. Must be provided as an array query
              string parameter. Use `__empty__` to select subviews where the dimension has no
              value.

              Example: `values[]=US&values[]=FR`

          breakdown_value_limit: Number of breakdown rows to include per selected dimension value.

          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          group_by: Subview attributes to group the results by. Must be provided as an array query
              string parameter. Currently only supported for the `rendition` subview type, as
              any combination of the 6 enum values below.

              If omitted, defaults to grouping by every attribute available for the subview
              type.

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{metric_id}/{subview_type}/comparison",
                metric_id=metric_id,
                subview_type=subview_type,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "dimension": dimension,
                        "values": values,
                        "breakdown_value_limit": breakdown_value_limit,
                        "filters": filters,
                        "group_by": group_by,
                        "timeframe": timeframe,
                    },
                    subview_metric_list_comparison_values_params.SubviewMetricListComparisonValuesParams,
                ),
            ),
            cast_to=SubviewComparisonValuesResponse,
        )

    def list_dimension_values(
        self,
        subview_type: Literal["rendition", "playback_mode"],
        dimension_name: str,
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["playing_time", "value"] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        query: str | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SubviewDimensionValue, AsyncBasePage[SubviewDimensionValue]]:
        """
        Returns the distinct values for a dimension, each annotated with the total
        playing time across all matching values. Sorted by playing time descending by
        default.

        Args:
          filters: Filter results using key:value pairs. Must be provided as an array query string
              parameter.

              The set of filterable dimensions is distinct from the main Data API's
              dimensions, and depends on the subview type — see the List Subview Dimensions
              endpoint for the valid names.

              - `filters[]=dimension:value` - Include rows where dimension equals value
              - `filters[]=!dimension:value` - Exclude rows where dimension equals value
              - `filters[]=dimension:__empty__` - Include rows where the dimension has no
                value

              Example: `filters[]=country:US`

          limit: Number of items to include in the response.

          order_by: Value to order the results by.

          order_direction: Sort order.

          page: Offset by this many pages, of the size of `limit`

          query: Only return dimension values containing this substring.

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
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        if not dimension_name:
            raise ValueError(f"Expected a non-empty value for `dimension_name` but received {dimension_name!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/data/v1/subview-metrics/{subview_type}/dimensions/{dimension_name}",
                subview_type=subview_type,
                dimension_name=dimension_name,
            ),
            page=AsyncBasePage[SubviewDimensionValue],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "limit": limit,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "query": query,
                        "timeframe": timeframe,
                    },
                    subview_metric_list_dimension_values_params.SubviewMetricListDimensionValuesParams,
                ),
            ),
            model=SubviewDimensionValue,
        )

    async def list_dimensions(
        self,
        subview_type: Literal["rendition", "playback_mode"],
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SubviewDimensionsResponse:
        """
        Lists the dimensions available for filtering and breaking down subview metrics
        for the given subview type. `view` dimensions describe the parent video view;
        `subview` dimensions are specific to the subview type itself (for example,
        rendition attributes for `rendition` subviews).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not subview_type:
            raise ValueError(f"Expected a non-empty value for `subview_type` but received {subview_type!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/subview-metrics/{subview_type}/dimensions", subview_type=subview_type),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SubviewDimensionsResponse,
        )


class SubviewMetricsResourceWithRawResponse:
    def __init__(self, subview_metrics: SubviewMetricsResource) -> None:
        self._subview_metrics = subview_metrics

        self.get_breakdown_timeseries = to_raw_response_wrapper(
            subview_metrics.get_breakdown_timeseries,
        )
        self.get_overall_values = to_raw_response_wrapper(
            subview_metrics.get_overall_values,
        )
        self.list_breakdown_values = to_raw_response_wrapper(
            subview_metrics.list_breakdown_values,
        )
        self.list_comparison_values = to_raw_response_wrapper(
            subview_metrics.list_comparison_values,
        )
        self.list_dimension_values = to_raw_response_wrapper(
            subview_metrics.list_dimension_values,
        )
        self.list_dimensions = to_raw_response_wrapper(
            subview_metrics.list_dimensions,
        )


class AsyncSubviewMetricsResourceWithRawResponse:
    def __init__(self, subview_metrics: AsyncSubviewMetricsResource) -> None:
        self._subview_metrics = subview_metrics

        self.get_breakdown_timeseries = async_to_raw_response_wrapper(
            subview_metrics.get_breakdown_timeseries,
        )
        self.get_overall_values = async_to_raw_response_wrapper(
            subview_metrics.get_overall_values,
        )
        self.list_breakdown_values = async_to_raw_response_wrapper(
            subview_metrics.list_breakdown_values,
        )
        self.list_comparison_values = async_to_raw_response_wrapper(
            subview_metrics.list_comparison_values,
        )
        self.list_dimension_values = async_to_raw_response_wrapper(
            subview_metrics.list_dimension_values,
        )
        self.list_dimensions = async_to_raw_response_wrapper(
            subview_metrics.list_dimensions,
        )


class SubviewMetricsResourceWithStreamingResponse:
    def __init__(self, subview_metrics: SubviewMetricsResource) -> None:
        self._subview_metrics = subview_metrics

        self.get_breakdown_timeseries = to_streamed_response_wrapper(
            subview_metrics.get_breakdown_timeseries,
        )
        self.get_overall_values = to_streamed_response_wrapper(
            subview_metrics.get_overall_values,
        )
        self.list_breakdown_values = to_streamed_response_wrapper(
            subview_metrics.list_breakdown_values,
        )
        self.list_comparison_values = to_streamed_response_wrapper(
            subview_metrics.list_comparison_values,
        )
        self.list_dimension_values = to_streamed_response_wrapper(
            subview_metrics.list_dimension_values,
        )
        self.list_dimensions = to_streamed_response_wrapper(
            subview_metrics.list_dimensions,
        )


class AsyncSubviewMetricsResourceWithStreamingResponse:
    def __init__(self, subview_metrics: AsyncSubviewMetricsResource) -> None:
        self._subview_metrics = subview_metrics

        self.get_breakdown_timeseries = async_to_streamed_response_wrapper(
            subview_metrics.get_breakdown_timeseries,
        )
        self.get_overall_values = async_to_streamed_response_wrapper(
            subview_metrics.get_overall_values,
        )
        self.list_breakdown_values = async_to_streamed_response_wrapper(
            subview_metrics.list_breakdown_values,
        )
        self.list_comparison_values = async_to_streamed_response_wrapper(
            subview_metrics.list_comparison_values,
        )
        self.list_dimension_values = async_to_streamed_response_wrapper(
            subview_metrics.list_dimension_values,
        )
        self.list_dimensions = async_to_streamed_response_wrapper(
            subview_metrics.list_dimensions,
        )
