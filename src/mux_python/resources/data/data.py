# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .errors import (
    ErrorsResource,
    AsyncErrorsResource,
    ErrorsResourceWithRawResponse,
    AsyncErrorsResourceWithRawResponse,
    ErrorsResourceWithStreamingResponse,
    AsyncErrorsResourceWithStreamingResponse,
)
from .exports import (
    ExportsResource,
    AsyncExportsResource,
    ExportsResourceWithRawResponse,
    AsyncExportsResourceWithRawResponse,
    ExportsResourceWithStreamingResponse,
    AsyncExportsResourceWithStreamingResponse,
)
from .metrics import (
    MetricsResource,
    AsyncMetricsResource,
    MetricsResourceWithRawResponse,
    AsyncMetricsResourceWithRawResponse,
    MetricsResourceWithStreamingResponse,
    AsyncMetricsResourceWithStreamingResponse,
)
from ..._compat import cached_property
from .incidents import (
    IncidentsResource,
    AsyncIncidentsResource,
    IncidentsResourceWithRawResponse,
    AsyncIncidentsResourceWithRawResponse,
    IncidentsResourceWithStreamingResponse,
    AsyncIncidentsResourceWithStreamingResponse,
)
from .dimensions import (
    DimensionsResource,
    AsyncDimensionsResource,
    DimensionsResourceWithRawResponse,
    AsyncDimensionsResourceWithRawResponse,
    DimensionsResourceWithStreamingResponse,
    AsyncDimensionsResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from .annotations import (
    AnnotationsResource,
    AsyncAnnotationsResource,
    AnnotationsResourceWithRawResponse,
    AsyncAnnotationsResourceWithRawResponse,
    AnnotationsResourceWithStreamingResponse,
    AsyncAnnotationsResourceWithStreamingResponse,
)
from .video_views import (
    VideoViewsResource,
    AsyncVideoViewsResource,
    VideoViewsResourceWithRawResponse,
    AsyncVideoViewsResourceWithRawResponse,
    VideoViewsResourceWithStreamingResponse,
    AsyncVideoViewsResourceWithStreamingResponse,
)
from .subview_metrics import (
    SubviewMetricsResource,
    AsyncSubviewMetricsResource,
    SubviewMetricsResourceWithRawResponse,
    AsyncSubviewMetricsResourceWithRawResponse,
    SubviewMetricsResourceWithStreamingResponse,
    AsyncSubviewMetricsResourceWithStreamingResponse,
)
from .engagement.engagement import (
    EngagementResource,
    AsyncEngagementResource,
    EngagementResourceWithRawResponse,
    AsyncEngagementResourceWithRawResponse,
    EngagementResourceWithStreamingResponse,
    AsyncEngagementResourceWithStreamingResponse,
)
from .monitoring.monitoring import (
    MonitoringResource,
    AsyncMonitoringResource,
    MonitoringResourceWithRawResponse,
    AsyncMonitoringResourceWithRawResponse,
    MonitoringResourceWithStreamingResponse,
    AsyncMonitoringResourceWithStreamingResponse,
)

__all__ = ["DataResource", "AsyncDataResource"]


class DataResource(SyncAPIResource):
    @cached_property
    def dimensions(self) -> DimensionsResource:
        """Dimensions are the types of metadata that can be collected for a video view.

        Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
        """
        return DimensionsResource(self._client)

    @cached_property
    def monitoring(self) -> MonitoringResource:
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
        return MonitoringResource(self._client)

    @cached_property
    def errors(self) -> ErrorsResource:
        """Playback errors are tracked and aggregated by Mux Data.

        Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
        """
        return ErrorsResource(self._client)

    @cached_property
    def exports(self) -> ExportsResource:
        """
        Exports allow you to download the daily CSV files that are generated from the video views that occurred in the previous day. Please contact [support](mailto:support@mux.com) for information about enabling exports for your organization.
        """
        return ExportsResource(self._client)

    @cached_property
    def incidents(self) -> IncidentsResource:
        """Incidents occur when an anomaly alert is triggered in Mux Data.

        The Incidents API provides operations related to the raising and managing of alerting incidents.
        """
        return IncidentsResource(self._client)

    @cached_property
    def metrics(self) -> MetricsResource:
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
        return MetricsResource(self._client)

    @cached_property
    def subview_metrics(self) -> SubviewMetricsResource:
        """
        A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

        Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
        """
        return SubviewMetricsResource(self._client)

    @cached_property
    def video_views(self) -> VideoViewsResource:
        """An individual video view tracked by Mux Data.

        For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
        """
        return VideoViewsResource(self._client)

    @cached_property
    def annotations(self) -> AnnotationsResource:
        """
        Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
        """
        return AnnotationsResource(self._client)

    @cached_property
    def engagement(self) -> EngagementResource:
        return EngagementResource(self._client)

    @cached_property
    def with_raw_response(self) -> DataResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return DataResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DataResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return DataResourceWithStreamingResponse(self)


class AsyncDataResource(AsyncAPIResource):
    @cached_property
    def dimensions(self) -> AsyncDimensionsResource:
        """Dimensions are the types of metadata that can be collected for a video view.

        Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
        """
        return AsyncDimensionsResource(self._client)

    @cached_property
    def monitoring(self) -> AsyncMonitoringResource:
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
        return AsyncMonitoringResource(self._client)

    @cached_property
    def errors(self) -> AsyncErrorsResource:
        """Playback errors are tracked and aggregated by Mux Data.

        Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
        """
        return AsyncErrorsResource(self._client)

    @cached_property
    def exports(self) -> AsyncExportsResource:
        """
        Exports allow you to download the daily CSV files that are generated from the video views that occurred in the previous day. Please contact [support](mailto:support@mux.com) for information about enabling exports for your organization.
        """
        return AsyncExportsResource(self._client)

    @cached_property
    def incidents(self) -> AsyncIncidentsResource:
        """Incidents occur when an anomaly alert is triggered in Mux Data.

        The Incidents API provides operations related to the raising and managing of alerting incidents.
        """
        return AsyncIncidentsResource(self._client)

    @cached_property
    def metrics(self) -> AsyncMetricsResource:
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
        return AsyncMetricsResource(self._client)

    @cached_property
    def subview_metrics(self) -> AsyncSubviewMetricsResource:
        """
        A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

        Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
        """
        return AsyncSubviewMetricsResource(self._client)

    @cached_property
    def video_views(self) -> AsyncVideoViewsResource:
        """An individual video view tracked by Mux Data.

        For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
        """
        return AsyncVideoViewsResource(self._client)

    @cached_property
    def annotations(self) -> AsyncAnnotationsResource:
        """
        Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
        """
        return AsyncAnnotationsResource(self._client)

    @cached_property
    def engagement(self) -> AsyncEngagementResource:
        return AsyncEngagementResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDataResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDataResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDataResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncDataResourceWithStreamingResponse(self)


class DataResourceWithRawResponse:
    def __init__(self, data: DataResource) -> None:
        self._data = data

    @cached_property
    def dimensions(self) -> DimensionsResourceWithRawResponse:
        """Dimensions are the types of metadata that can be collected for a video view.

        Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
        """
        return DimensionsResourceWithRawResponse(self._data.dimensions)

    @cached_property
    def monitoring(self) -> MonitoringResourceWithRawResponse:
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
        return MonitoringResourceWithRawResponse(self._data.monitoring)

    @cached_property
    def errors(self) -> ErrorsResourceWithRawResponse:
        """Playback errors are tracked and aggregated by Mux Data.

        Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
        """
        return ErrorsResourceWithRawResponse(self._data.errors)

    @cached_property
    def exports(self) -> ExportsResourceWithRawResponse:
        """
        Exports allow you to download the daily CSV files that are generated from the video views that occurred in the previous day. Please contact [support](mailto:support@mux.com) for information about enabling exports for your organization.
        """
        return ExportsResourceWithRawResponse(self._data.exports)

    @cached_property
    def incidents(self) -> IncidentsResourceWithRawResponse:
        """Incidents occur when an anomaly alert is triggered in Mux Data.

        The Incidents API provides operations related to the raising and managing of alerting incidents.
        """
        return IncidentsResourceWithRawResponse(self._data.incidents)

    @cached_property
    def metrics(self) -> MetricsResourceWithRawResponse:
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
        return MetricsResourceWithRawResponse(self._data.metrics)

    @cached_property
    def subview_metrics(self) -> SubviewMetricsResourceWithRawResponse:
        """
        A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

        Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
        """
        return SubviewMetricsResourceWithRawResponse(self._data.subview_metrics)

    @cached_property
    def video_views(self) -> VideoViewsResourceWithRawResponse:
        """An individual video view tracked by Mux Data.

        For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
        """
        return VideoViewsResourceWithRawResponse(self._data.video_views)

    @cached_property
    def annotations(self) -> AnnotationsResourceWithRawResponse:
        """
        Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
        """
        return AnnotationsResourceWithRawResponse(self._data.annotations)

    @cached_property
    def engagement(self) -> EngagementResourceWithRawResponse:
        return EngagementResourceWithRawResponse(self._data.engagement)


class AsyncDataResourceWithRawResponse:
    def __init__(self, data: AsyncDataResource) -> None:
        self._data = data

    @cached_property
    def dimensions(self) -> AsyncDimensionsResourceWithRawResponse:
        """Dimensions are the types of metadata that can be collected for a video view.

        Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
        """
        return AsyncDimensionsResourceWithRawResponse(self._data.dimensions)

    @cached_property
    def monitoring(self) -> AsyncMonitoringResourceWithRawResponse:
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
        return AsyncMonitoringResourceWithRawResponse(self._data.monitoring)

    @cached_property
    def errors(self) -> AsyncErrorsResourceWithRawResponse:
        """Playback errors are tracked and aggregated by Mux Data.

        Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
        """
        return AsyncErrorsResourceWithRawResponse(self._data.errors)

    @cached_property
    def exports(self) -> AsyncExportsResourceWithRawResponse:
        """
        Exports allow you to download the daily CSV files that are generated from the video views that occurred in the previous day. Please contact [support](mailto:support@mux.com) for information about enabling exports for your organization.
        """
        return AsyncExportsResourceWithRawResponse(self._data.exports)

    @cached_property
    def incidents(self) -> AsyncIncidentsResourceWithRawResponse:
        """Incidents occur when an anomaly alert is triggered in Mux Data.

        The Incidents API provides operations related to the raising and managing of alerting incidents.
        """
        return AsyncIncidentsResourceWithRawResponse(self._data.incidents)

    @cached_property
    def metrics(self) -> AsyncMetricsResourceWithRawResponse:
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
        return AsyncMetricsResourceWithRawResponse(self._data.metrics)

    @cached_property
    def subview_metrics(self) -> AsyncSubviewMetricsResourceWithRawResponse:
        """
        A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

        Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
        """
        return AsyncSubviewMetricsResourceWithRawResponse(self._data.subview_metrics)

    @cached_property
    def video_views(self) -> AsyncVideoViewsResourceWithRawResponse:
        """An individual video view tracked by Mux Data.

        For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
        """
        return AsyncVideoViewsResourceWithRawResponse(self._data.video_views)

    @cached_property
    def annotations(self) -> AsyncAnnotationsResourceWithRawResponse:
        """
        Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
        """
        return AsyncAnnotationsResourceWithRawResponse(self._data.annotations)

    @cached_property
    def engagement(self) -> AsyncEngagementResourceWithRawResponse:
        return AsyncEngagementResourceWithRawResponse(self._data.engagement)


class DataResourceWithStreamingResponse:
    def __init__(self, data: DataResource) -> None:
        self._data = data

    @cached_property
    def dimensions(self) -> DimensionsResourceWithStreamingResponse:
        """Dimensions are the types of metadata that can be collected for a video view.

        Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
        """
        return DimensionsResourceWithStreamingResponse(self._data.dimensions)

    @cached_property
    def monitoring(self) -> MonitoringResourceWithStreamingResponse:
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
        return MonitoringResourceWithStreamingResponse(self._data.monitoring)

    @cached_property
    def errors(self) -> ErrorsResourceWithStreamingResponse:
        """Playback errors are tracked and aggregated by Mux Data.

        Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
        """
        return ErrorsResourceWithStreamingResponse(self._data.errors)

    @cached_property
    def exports(self) -> ExportsResourceWithStreamingResponse:
        """
        Exports allow you to download the daily CSV files that are generated from the video views that occurred in the previous day. Please contact [support](mailto:support@mux.com) for information about enabling exports for your organization.
        """
        return ExportsResourceWithStreamingResponse(self._data.exports)

    @cached_property
    def incidents(self) -> IncidentsResourceWithStreamingResponse:
        """Incidents occur when an anomaly alert is triggered in Mux Data.

        The Incidents API provides operations related to the raising and managing of alerting incidents.
        """
        return IncidentsResourceWithStreamingResponse(self._data.incidents)

    @cached_property
    def metrics(self) -> MetricsResourceWithStreamingResponse:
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
        return MetricsResourceWithStreamingResponse(self._data.metrics)

    @cached_property
    def subview_metrics(self) -> SubviewMetricsResourceWithStreamingResponse:
        """
        A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

        Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
        """
        return SubviewMetricsResourceWithStreamingResponse(self._data.subview_metrics)

    @cached_property
    def video_views(self) -> VideoViewsResourceWithStreamingResponse:
        """An individual video view tracked by Mux Data.

        For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
        """
        return VideoViewsResourceWithStreamingResponse(self._data.video_views)

    @cached_property
    def annotations(self) -> AnnotationsResourceWithStreamingResponse:
        """
        Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
        """
        return AnnotationsResourceWithStreamingResponse(self._data.annotations)

    @cached_property
    def engagement(self) -> EngagementResourceWithStreamingResponse:
        return EngagementResourceWithStreamingResponse(self._data.engagement)


class AsyncDataResourceWithStreamingResponse:
    def __init__(self, data: AsyncDataResource) -> None:
        self._data = data

    @cached_property
    def dimensions(self) -> AsyncDimensionsResourceWithStreamingResponse:
        """Dimensions are the types of metadata that can be collected for a video view.

        Some dimensions are collected automatically based on the playback or device, such as the viewer's Country or the device information. Other dimensions are specified by the developer when configuring a Mux Data video view such as the video title. The Dimensions APIs allow you to get a list of the supported dimensions and their values.
        """
        return AsyncDimensionsResourceWithStreamingResponse(self._data.dimensions)

    @cached_property
    def monitoring(self) -> AsyncMonitoringResourceWithStreamingResponse:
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
        return AsyncMonitoringResourceWithStreamingResponse(self._data.monitoring)

    @cached_property
    def errors(self) -> AsyncErrorsResourceWithStreamingResponse:
        """Playback errors are tracked and aggregated by Mux Data.

        Errors can be listed by the API, which contains data about the error code, message, and how often the error occurred.
        """
        return AsyncErrorsResourceWithStreamingResponse(self._data.errors)

    @cached_property
    def exports(self) -> AsyncExportsResourceWithStreamingResponse:
        """
        Exports allow you to download the daily CSV files that are generated from the video views that occurred in the previous day. Please contact [support](mailto:support@mux.com) for information about enabling exports for your organization.
        """
        return AsyncExportsResourceWithStreamingResponse(self._data.exports)

    @cached_property
    def incidents(self) -> AsyncIncidentsResourceWithStreamingResponse:
        """Incidents occur when an anomaly alert is triggered in Mux Data.

        The Incidents API provides operations related to the raising and managing of alerting incidents.
        """
        return AsyncIncidentsResourceWithStreamingResponse(self._data.incidents)

    @cached_property
    def metrics(self) -> AsyncMetricsResourceWithStreamingResponse:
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
        return AsyncMetricsResourceWithStreamingResponse(self._data.metrics)

    @cached_property
    def subview_metrics(self) -> AsyncSubviewMetricsResourceWithStreamingResponse:
        """
        A single video view is made up of one or more subviews — for example, a `rendition` subview tracks a continuous period spent at a specific video quality level, and a `playback_mode` subview tracks a continuous period in a specific playback mode (such as fullscreen or picture-in-picture).

        Subview metrics let you measure and filter on this subview-level data directly, rather than relying only on view-level metrics. For example, you can find out how much playing time was spent at 1080p vs. 720p, or broken down further by country.
        """
        return AsyncSubviewMetricsResourceWithStreamingResponse(self._data.subview_metrics)

    @cached_property
    def video_views(self) -> AsyncVideoViewsResourceWithStreamingResponse:
        """An individual video view tracked by Mux Data.

        For the full list of properties for each view please refer to the table of data fields in the [Export raw video view data guide](https://docs.mux.com/guides/export-raw-video-view-data).
        """
        return AsyncVideoViewsResourceWithStreamingResponse(self._data.video_views)

    @cached_property
    def annotations(self) -> AsyncAnnotationsResourceWithStreamingResponse:
        """
        Annotations allow you to add notes at a specific datetime to view in the Mux Data dashboard.
        """
        return AsyncAnnotationsResourceWithStreamingResponse(self._data.annotations)

    @cached_property
    def engagement(self) -> AsyncEngagementResourceWithStreamingResponse:
        return AsyncEngagementResourceWithStreamingResponse(self._data.engagement)
