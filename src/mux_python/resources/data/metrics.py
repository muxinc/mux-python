# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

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
    metric_list_params,
    metric_get_insights_params,
    metric_get_timeseries_params,
    metric_get_overall_values_params,
    metric_list_breakdown_values_params,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.data.breakdown_value import BreakdownValue
from ...types.data.insights_response import InsightsResponse
from ...types.data.overall_values_response import OverallValuesResponse
from ...types.data.all_metric_values_response import AllMetricValuesResponse
from ...types.data.metric_timeseries_data_response import MetricTimeseriesDataResponse

__all__ = ["MetricsResource", "AsyncMetricsResource"]


class MetricsResource(SyncAPIResource):
    """
    Historical metrics are used for tracking KPIs, diagnosing issues, and
    measuring viewers' quality of experience. Metrics are calculated using the
    video views that have been completed and are bucketed on the view end time
    for quality of experience metrics and view start time for engagement
    metrics. Historical metrics provide a large collection of dimensions that
    can be used to aggregate quality of experience based on view metadata. You
    can also easily compare experiences across viewer populations to, for
    example, find issues with specific devices or geographies.

    Historical metrics are similar but not directly comparable to the real-time
    metrics in the Real-time APIs. These metrics are aggregated for long-term
    storage historical reporting and are generated using different viewer
    populations.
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
        dimension: Literal[
            "asn",
            "asset_id",
            "browser",
            "browser_version",
            "cdn",
            "continent_code",
            "country",
            "custom_1",
            "custom_2",
            "custom_3",
            "custom_4",
            "custom_5",
            "custom_6",
            "custom_7",
            "custom_8",
            "custom_9",
            "custom_10",
            "exit_before_video_start",
            "experiment_name",
            "live_stream_id",
            "operating_system",
            "operating_system_version",
            "page_type",
            "page_url",
            "playback_failure",
            "playback_business_exception",
            "playback_id",
            "player_autoplay",
            "player_error_code",
            "player_mux_plugin_name",
            "player_mux_plugin_version",
            "player_name",
            "player_preload",
            "player_remote_played",
            "player_software",
            "player_software_version",
            "player_version",
            "preroll_ad_asset_hostname",
            "preroll_ad_tag_hostname",
            "preroll_played",
            "preroll_requested",
            "region",
            "source_hostname",
            "source_type",
            "stream_type",
            "sub_property_id",
            "video_content_type",
            "video_encoding_variant",
            "video_id",
            "video_series",
            "video_startup_failure",
            "video_startup_business_exception",
            "video_title",
            "view_drm_type",
            "view_has_ad",
            "view_session_id",
            "viewer_connection_type",
            "viewer_device_category",
            "viewer_device_manufacturer",
            "viewer_device_model",
            "viewer_device_name",
            "viewer_user_id",
            "ad_playback_failure",
            "content_playback_failure",
            "view_dropped",
            "client_application_name",
            "client_application_version",
            "video_affiliate",
            "viewer_plan",
            "viewer_plan_status",
            "viewer_plan_category",
            "view_drm_level",
            "video_brand",
            "used_pip",
            "time_shift_enabled",
            "used_captions",
            "video_codec",
            "audio_codec",
            "video_dynamic_range_type",
            "view_cdn_edge_pop",
            "view_cdn_origin",
            "video_creator_id",
            "video_cdn_trace",
        ]
        | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        value: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AllMetricValuesResponse:
        """
        List all of the values across every breakdown for a specific metric.

        Args:
          dimension: Dimension the specified value belongs to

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

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          value: Value to show all available metrics for

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/data/v1/metrics/comparison"
            if self._client._base_url_overridden
            else "https://api.mux.com/data/v1/metrics/comparison",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "dimension": dimension,
                        "filters": filters,
                        "metric_filters": metric_filters,
                        "timeframe": timeframe,
                        "value": value,
                    },
                    metric_list_params.MetricListParams,
                ),
            ),
            cast_to=AllMetricValuesResponse,
        )

    def get_insights(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InsightsResponse:
        """Returns a list of insights for a metric.

        These are the worst performing values
        across all breakdowns sorted by how much they negatively impact a specific
        metric.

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

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/insights", metric_id=metric_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    metric_get_insights_params.MetricGetInsightsParams,
                ),
            ),
            cast_to=InsightsResponse,
        )

    def get_overall_values(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OverallValuesResponse:
        """
        Returns the overall value for a specific metric, as well as the total view count
        and watch time.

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

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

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
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/overall", metric_id=metric_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "timeframe": timeframe,
                    },
                    metric_get_overall_values_params.MetricGetOverallValuesParams,
                ),
            ),
            cast_to=OverallValuesResponse,
        )

    def get_timeseries(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: Literal["minute", "ten_minutes", "hour", "day"] | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricTimeseriesDataResponse:
        """
        Returns timeseries data for a specific metric.

        Each interval represented in the data array contains an array with the following
        values:

        - the first element is the interval time
        - the second element is the calculated metric value
        - the third element is the number of views in the interval that have a valid
          metric value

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

          group_by: Time granularity to group results by. If this value is omitted, a default
              granularity is chosen based on the timeframe.

              For timeframes of less than 90 minutes, the default granularity is `minute`.
              Between 90 minutes and 6 hours, the default granularity is `ten_minutes`.
              Between 6 hours and 15 days inclusive, the default granularity is `hour`. The
              granularity of timeframes that exceed 15 days is `day`. This default behavior is
              subject to change; it is strongly suggested that you explicitly specify the
              granularity.

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/timeseries", metric_id=metric_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filters": filters,
                        "group_by": group_by,
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    metric_get_timeseries_params.MetricGetTimeseriesParams,
                ),
            ),
            cast_to=MetricTimeseriesDataResponse,
        )

    def list_breakdown_values(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: Literal[
            "asn",
            "asset_id",
            "browser",
            "browser_version",
            "cdn",
            "continent_code",
            "country",
            "custom_1",
            "custom_2",
            "custom_3",
            "custom_4",
            "custom_5",
            "custom_6",
            "custom_7",
            "custom_8",
            "custom_9",
            "custom_10",
            "exit_before_video_start",
            "experiment_name",
            "live_stream_id",
            "operating_system",
            "operating_system_version",
            "page_type",
            "page_url",
            "playback_failure",
            "playback_business_exception",
            "playback_id",
            "player_autoplay",
            "player_error_code",
            "player_mux_plugin_name",
            "player_mux_plugin_version",
            "player_name",
            "player_preload",
            "player_remote_played",
            "player_software",
            "player_software_version",
            "player_version",
            "preroll_ad_asset_hostname",
            "preroll_ad_tag_hostname",
            "preroll_played",
            "preroll_requested",
            "region",
            "source_hostname",
            "source_type",
            "stream_type",
            "sub_property_id",
            "video_content_type",
            "video_encoding_variant",
            "video_id",
            "video_series",
            "video_startup_business_exception",
            "video_startup_failure",
            "video_title",
            "view_drm_type",
            "view_has_ad",
            "view_session_id",
            "viewer_connection_type",
            "viewer_device_category",
            "viewer_device_manufacturer",
            "viewer_device_model",
            "viewer_device_name",
            "viewer_user_id",
            "ad_playback_failure",
            "content_playback_failure",
            "view_dropped",
            "client_application_name",
            "client_application_version",
            "video_affiliate",
            "viewer_plan",
            "viewer_plan_status",
            "viewer_plan_category",
            "view_drm_level",
            "video_brand",
            "used_pip",
            "time_shift_enabled",
            "used_captions",
            "video_codec",
            "audio_codec",
            "video_dynamic_range_type",
            "view_cdn_edge_pop",
            "view_cdn_origin",
            "video_creator_id",
            "video_cdn_trace",
            "video_source_height_initial",
            "video_source_width_initial",
            "video_source_bitrate_initial",
            "video_codec_initial",
            "audio_codec_initial",
            "video_source_fps_initial",
            "video_dynamic_range_type_initial",
            "video_source_fps",
            "video_source_bitrate",
            "video_source_height",
            "video_source_width",
        ]
        | Omit = omit,
        limit: int | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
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
    ) -> SyncBasePage[BreakdownValue]:
        """
        List the breakdown values for a specific metric.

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

          group_by: Breakdown value to group the results by

          limit: Number of items to include in the response

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/breakdown", metric_id=metric_id),
            page=SyncBasePage[BreakdownValue],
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
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    metric_list_breakdown_values_params.MetricListBreakdownValuesParams,
                ),
            ),
            model=BreakdownValue,
        )


class AsyncMetricsResource(AsyncAPIResource):
    """
    Historical metrics are used for tracking KPIs, diagnosing issues, and
    measuring viewers' quality of experience. Metrics are calculated using the
    video views that have been completed and are bucketed on the view end time
    for quality of experience metrics and view start time for engagement
    metrics. Historical metrics provide a large collection of dimensions that
    can be used to aggregate quality of experience based on view metadata. You
    can also easily compare experiences across viewer populations to, for
    example, find issues with specific devices or geographies.

    Historical metrics are similar but not directly comparable to the real-time
    metrics in the Real-time APIs. These metrics are aggregated for long-term
    storage historical reporting and are generated using different viewer
    populations.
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
        dimension: Literal[
            "asn",
            "asset_id",
            "browser",
            "browser_version",
            "cdn",
            "continent_code",
            "country",
            "custom_1",
            "custom_2",
            "custom_3",
            "custom_4",
            "custom_5",
            "custom_6",
            "custom_7",
            "custom_8",
            "custom_9",
            "custom_10",
            "exit_before_video_start",
            "experiment_name",
            "live_stream_id",
            "operating_system",
            "operating_system_version",
            "page_type",
            "page_url",
            "playback_failure",
            "playback_business_exception",
            "playback_id",
            "player_autoplay",
            "player_error_code",
            "player_mux_plugin_name",
            "player_mux_plugin_version",
            "player_name",
            "player_preload",
            "player_remote_played",
            "player_software",
            "player_software_version",
            "player_version",
            "preroll_ad_asset_hostname",
            "preroll_ad_tag_hostname",
            "preroll_played",
            "preroll_requested",
            "region",
            "source_hostname",
            "source_type",
            "stream_type",
            "sub_property_id",
            "video_content_type",
            "video_encoding_variant",
            "video_id",
            "video_series",
            "video_startup_failure",
            "video_startup_business_exception",
            "video_title",
            "view_drm_type",
            "view_has_ad",
            "view_session_id",
            "viewer_connection_type",
            "viewer_device_category",
            "viewer_device_manufacturer",
            "viewer_device_model",
            "viewer_device_name",
            "viewer_user_id",
            "ad_playback_failure",
            "content_playback_failure",
            "view_dropped",
            "client_application_name",
            "client_application_version",
            "video_affiliate",
            "viewer_plan",
            "viewer_plan_status",
            "viewer_plan_category",
            "view_drm_level",
            "video_brand",
            "used_pip",
            "time_shift_enabled",
            "used_captions",
            "video_codec",
            "audio_codec",
            "video_dynamic_range_type",
            "view_cdn_edge_pop",
            "view_cdn_origin",
            "video_creator_id",
            "video_cdn_trace",
        ]
        | Omit = omit,
        filters: SequenceNotStr[str] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        value: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AllMetricValuesResponse:
        """
        List all of the values across every breakdown for a specific metric.

        Args:
          dimension: Dimension the specified value belongs to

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

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

          timeframe: Timeframe window to limit results by. Must be provided as an array query string
              parameter (e.g. timeframe[]=).

              Accepted formats are...

              - array of epoch timestamps e.g. `timeframe[]=1498867200&timeframe[]=1498953600`
              - duration string e.g. `timeframe[]=24:hours or timeframe[]=7:days`

          value: Value to show all available metrics for

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/data/v1/metrics/comparison"
            if self._client._base_url_overridden
            else "https://api.mux.com/data/v1/metrics/comparison",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "dimension": dimension,
                        "filters": filters,
                        "metric_filters": metric_filters,
                        "timeframe": timeframe,
                        "value": value,
                    },
                    metric_list_params.MetricListParams,
                ),
            ),
            cast_to=AllMetricValuesResponse,
        )

    async def get_insights(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InsightsResponse:
        """Returns a list of insights for a metric.

        These are the worst performing values
        across all breakdowns sorted by how much they negatively impact a specific
        metric.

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

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/insights", metric_id=metric_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "filters": filters,
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    metric_get_insights_params.MetricGetInsightsParams,
                ),
            ),
            cast_to=InsightsResponse,
        )

    async def get_overall_values(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OverallValuesResponse:
        """
        Returns the overall value for a specific metric, as well as the total view count
        and watch time.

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

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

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
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/overall", metric_id=metric_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "filters": filters,
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "timeframe": timeframe,
                    },
                    metric_get_overall_values_params.MetricGetOverallValuesParams,
                ),
            ),
            cast_to=OverallValuesResponse,
        )

    async def get_timeseries(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: Literal["minute", "ten_minutes", "hour", "day"] | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
        metric_filters: SequenceNotStr[str] | Omit = omit,
        order_direction: Literal["asc", "desc"] | Omit = omit,
        timeframe: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MetricTimeseriesDataResponse:
        """
        Returns timeseries data for a specific metric.

        Each interval represented in the data array contains an array with the following
        values:

        - the first element is the interval time
        - the second element is the calculated metric value
        - the third element is the number of views in the interval that have a valid
          metric value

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

          group_by: Time granularity to group results by. If this value is omitted, a default
              granularity is chosen based on the timeframe.

              For timeframes of less than 90 minutes, the default granularity is `minute`.
              Between 90 minutes and 6 hours, the default granularity is `ten_minutes`.
              Between 6 hours and 15 days inclusive, the default granularity is `hour`. The
              granularity of timeframes that exceed 15 days is `day`. This default behavior is
              subject to change; it is strongly suggested that you explicitly specify the
              granularity.

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

          metric_filters: Limit the results to rows that match inequality conditions from provided metric
              comparison clauses. Must be provided as an array query string parameter.

              Possible filterable metrics are the same as the set of metric ids, with the
              exceptions of `exits_before_video_start`, `unique_viewers`,
              `video_startup_failure_percentage`, `view_dropped_percentage`, and `views`.

              Example:

              - `metric_filters[]=aggregate_startup_time>=1000`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/timeseries", metric_id=metric_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "filters": filters,
                        "group_by": group_by,
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "order_direction": order_direction,
                        "timeframe": timeframe,
                    },
                    metric_get_timeseries_params.MetricGetTimeseriesParams,
                ),
            ),
            cast_to=MetricTimeseriesDataResponse,
        )

    def list_breakdown_values(
        self,
        metric_id: Literal[
            "aggregate_startup_time",
            "downscale_percentage",
            "exits_before_video_start",
            "live_stream_latency",
            "max_downscale_percentage",
            "max_request_latency",
            "max_upscale_percentage",
            "page_load_time",
            "playback_failure_percentage",
            "playback_success_score",
            "player_startup_time",
            "playing_time",
            "rebuffer_count",
            "rebuffer_duration",
            "rebuffer_frequency",
            "rebuffer_percentage",
            "request_latency",
            "request_throughput",
            "rebuffer_score",
            "requests_for_first_preroll",
            "seek_latency",
            "startup_time_score",
            "unique_viewers",
            "upscale_percentage",
            "video_quality_score",
            "video_startup_preroll_load_time",
            "video_startup_preroll_request_time",
            "video_startup_time",
            "viewer_experience_score",
            "views",
            "weighted_average_bitrate",
            "video_startup_failure_percentage",
            "ad_attempt_count",
            "ad_break_count",
            "ad_break_error_count",
            "ad_break_error_percentage",
            "ad_error_count",
            "ad_error_percentage",
            "ad_exit_before_start_count",
            "ad_exit_before_start_percentage",
            "ad_impression_count",
            "ad_startup_error_count",
            "ad_startup_error_percentage",
            "playback_business_exception_percentage",
            "video_startup_business_exception_percentage",
            "view_content_startup_time",
            "ad_preroll_startup_time",
            "view_dropped_percentage",
            "rendition_change_count",
            "rendition_upshift_count",
            "rendition_downshift_count",
        ],
        *,
        filters: SequenceNotStr[str] | Omit = omit,
        group_by: Literal[
            "asn",
            "asset_id",
            "browser",
            "browser_version",
            "cdn",
            "continent_code",
            "country",
            "custom_1",
            "custom_2",
            "custom_3",
            "custom_4",
            "custom_5",
            "custom_6",
            "custom_7",
            "custom_8",
            "custom_9",
            "custom_10",
            "exit_before_video_start",
            "experiment_name",
            "live_stream_id",
            "operating_system",
            "operating_system_version",
            "page_type",
            "page_url",
            "playback_failure",
            "playback_business_exception",
            "playback_id",
            "player_autoplay",
            "player_error_code",
            "player_mux_plugin_name",
            "player_mux_plugin_version",
            "player_name",
            "player_preload",
            "player_remote_played",
            "player_software",
            "player_software_version",
            "player_version",
            "preroll_ad_asset_hostname",
            "preroll_ad_tag_hostname",
            "preroll_played",
            "preroll_requested",
            "region",
            "source_hostname",
            "source_type",
            "stream_type",
            "sub_property_id",
            "video_content_type",
            "video_encoding_variant",
            "video_id",
            "video_series",
            "video_startup_business_exception",
            "video_startup_failure",
            "video_title",
            "view_drm_type",
            "view_has_ad",
            "view_session_id",
            "viewer_connection_type",
            "viewer_device_category",
            "viewer_device_manufacturer",
            "viewer_device_model",
            "viewer_device_name",
            "viewer_user_id",
            "ad_playback_failure",
            "content_playback_failure",
            "view_dropped",
            "client_application_name",
            "client_application_version",
            "video_affiliate",
            "viewer_plan",
            "viewer_plan_status",
            "viewer_plan_category",
            "view_drm_level",
            "video_brand",
            "used_pip",
            "time_shift_enabled",
            "used_captions",
            "video_codec",
            "audio_codec",
            "video_dynamic_range_type",
            "view_cdn_edge_pop",
            "view_cdn_origin",
            "video_creator_id",
            "video_cdn_trace",
            "video_source_height_initial",
            "video_source_width_initial",
            "video_source_bitrate_initial",
            "video_codec_initial",
            "audio_codec_initial",
            "video_source_fps_initial",
            "video_dynamic_range_type_initial",
            "video_source_fps",
            "video_source_bitrate",
            "video_source_height",
            "video_source_width",
        ]
        | Omit = omit,
        limit: int | Omit = omit,
        measurement: Literal["95th", "median", "avg", "count", "sum"] | Omit = omit,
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
    ) -> AsyncPaginator[BreakdownValue, AsyncBasePage[BreakdownValue]]:
        """
        List the breakdown values for a specific metric.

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

          group_by: Breakdown value to group the results by

          limit: Number of items to include in the response

          measurement: Measurement for the provided metric. If omitted, the default for the metric will
              be used. The default measurement for each metric is: "sum" : `ad_attempt_count`,
              `ad_break_count`, `ad_break_error_count`, `ad_error_count`,
              `ad_impression_count`, `playing_time` "median" : `ad_preroll_startup_time`,
              `aggregate_startup_time`, `content_startup_time`, `max_downscale_percentage`,
              `max_upscale_percentage`, `page_load_time`, `player_average_live_latency`,
              `player_startup_time`, `rebuffer_count`, `rebuffer_duration`,
              `requests_for_first_preroll`, `video_startup_preroll_load_time`,
              `video_startup_preroll_request_time`, `video_startup_time`,
              `view_average_request_latency`, `view_average_request_throughput`,
              `view_max_request_latency`, `weighted_average_bitrate` "avg" :
              `ad_break_error_percentage`, `ad_error_percentage`,
              `ad_exit_before_start_count`, `ad_exit_before_start_percentage`,
              `ad_playback_failure_percentage`, `ad_startup_error_count`,
              `ad_startup_error_percentage`, `content_playback_failure_percentage`,
              `downscale_percentage`, `exits_before_video_start`,
              `playback_business_exception_percentage`, `playback_failure_percentage`,
              `playback_success_score`, `rebuffer_frequency`, `rebuffer_percentage`,
              `seek_latency`, `smoothness_score`, `startup_time_score`, `upscale_percentage`,
              `video_quality_score`, `video_startup_business_exception_percentage`,
              `video_startup_failure_percentage`, `view_dropped_percentage`,
              `viewer_experience_score` "count" : `started_views`, `unique_viewers`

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
        if not metric_id:
            raise ValueError(f"Expected a non-empty value for `metric_id` but received {metric_id!r}")
        return self._get_api_list(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/data/v1/metrics/{metric_id}/breakdown", metric_id=metric_id),
            page=AsyncBasePage[BreakdownValue],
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
                        "measurement": measurement,
                        "metric_filters": metric_filters,
                        "order_by": order_by,
                        "order_direction": order_direction,
                        "page": page,
                        "timeframe": timeframe,
                    },
                    metric_list_breakdown_values_params.MetricListBreakdownValuesParams,
                ),
            ),
            model=BreakdownValue,
        )


class MetricsResourceWithRawResponse:
    def __init__(self, metrics: MetricsResource) -> None:
        self._metrics = metrics

        self.list = to_raw_response_wrapper(
            metrics.list,
        )
        self.get_insights = to_raw_response_wrapper(
            metrics.get_insights,
        )
        self.get_overall_values = to_raw_response_wrapper(
            metrics.get_overall_values,
        )
        self.get_timeseries = to_raw_response_wrapper(
            metrics.get_timeseries,
        )
        self.list_breakdown_values = to_raw_response_wrapper(
            metrics.list_breakdown_values,
        )


class AsyncMetricsResourceWithRawResponse:
    def __init__(self, metrics: AsyncMetricsResource) -> None:
        self._metrics = metrics

        self.list = async_to_raw_response_wrapper(
            metrics.list,
        )
        self.get_insights = async_to_raw_response_wrapper(
            metrics.get_insights,
        )
        self.get_overall_values = async_to_raw_response_wrapper(
            metrics.get_overall_values,
        )
        self.get_timeseries = async_to_raw_response_wrapper(
            metrics.get_timeseries,
        )
        self.list_breakdown_values = async_to_raw_response_wrapper(
            metrics.list_breakdown_values,
        )


class MetricsResourceWithStreamingResponse:
    def __init__(self, metrics: MetricsResource) -> None:
        self._metrics = metrics

        self.list = to_streamed_response_wrapper(
            metrics.list,
        )
        self.get_insights = to_streamed_response_wrapper(
            metrics.get_insights,
        )
        self.get_overall_values = to_streamed_response_wrapper(
            metrics.get_overall_values,
        )
        self.get_timeseries = to_streamed_response_wrapper(
            metrics.get_timeseries,
        )
        self.list_breakdown_values = to_streamed_response_wrapper(
            metrics.list_breakdown_values,
        )


class AsyncMetricsResourceWithStreamingResponse:
    def __init__(self, metrics: AsyncMetricsResource) -> None:
        self._metrics = metrics

        self.list = async_to_streamed_response_wrapper(
            metrics.list,
        )
        self.get_insights = async_to_streamed_response_wrapper(
            metrics.get_insights,
        )
        self.get_overall_values = async_to_streamed_response_wrapper(
            metrics.get_overall_values,
        )
        self.get_timeseries = async_to_streamed_response_wrapper(
            metrics.get_timeseries,
        )
        self.list_breakdown_values = async_to_streamed_response_wrapper(
            metrics.list_breakdown_values,
        )
