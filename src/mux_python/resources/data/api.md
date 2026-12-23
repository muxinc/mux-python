# Data

## Dimensions

Types:

```python
from mux_python.types.data import DimensionValue, DimensionsResponse
```

Methods:

- <code title="get /data/v1/dimensions">client.data.dimensions.<a href="./dimensions.py">list</a>() -> <a href="../../types/data/dimensions_response.py">DimensionsResponse</a></code>
- <code title="get /data/v1/dimensions/{DIMENSION_ID}/elements">client.data.dimensions.<a href="./dimensions.py">list_trace_elements</a>(dimension_id, \*\*<a href="../../types/data/dimension_list_trace_elements_params.py">params</a>) -> <a href="../../types/data/dimension_value.py">SyncBasePage[DimensionValue]</a></code>
- <code title="get /data/v1/dimensions/{DIMENSION_ID}">client.data.dimensions.<a href="./dimensions.py">list_values</a>(dimension_id, \*\*<a href="../../types/data/dimension_list_values_params.py">params</a>) -> <a href="../../types/data/dimension_value.py">SyncBasePage[DimensionValue]</a></code>

## Monitoring

Types:

```python
from mux_python.types.data import MonitoringListDimensionsResponse
```

Methods:

- <code title="get /data/v1/monitoring/dimensions">client.data.monitoring.<a href="./monitoring/monitoring.py">list_dimensions</a>() -> <a href="../../types/data/monitoring_list_dimensions_response.py">MonitoringListDimensionsResponse</a></code>

### Metrics

Types:

```python
from mux_python.types.data.monitoring import (
    MetricListResponse,
    MetricGetBreakdownResponse,
    MetricGetBreakdownTimeseriesResponse,
    MetricGetHistogramTimeseriesResponse,
    MetricGetTimeseriesResponse,
)
```

Methods:

- <code title="get /data/v1/monitoring/metrics">client.data.monitoring.metrics.<a href="./monitoring/metrics.py">list</a>() -> <a href="../../types/data/monitoring/metric_list_response.py">MetricListResponse</a></code>
- <code title="get /data/v1/monitoring/metrics/{MONITORING_METRIC_ID}/breakdown">client.data.monitoring.metrics.<a href="./monitoring/metrics.py">get_breakdown</a>(monitoring_metric_id, \*\*<a href="../../types/data/monitoring/metric_get_breakdown_params.py">params</a>) -> <a href="../../types/data/monitoring/metric_get_breakdown_response.py">MetricGetBreakdownResponse</a></code>
- <code title="get /data/v1/monitoring/metrics/{MONITORING_METRIC_ID}/breakdown-timeseries">client.data.monitoring.metrics.<a href="./monitoring/metrics.py">get_breakdown_timeseries</a>(monitoring_metric_id, \*\*<a href="../../types/data/monitoring/metric_get_breakdown_timeseries_params.py">params</a>) -> <a href="../../types/data/monitoring/metric_get_breakdown_timeseries_response.py">MetricGetBreakdownTimeseriesResponse</a></code>
- <code title="get /data/v1/monitoring/metrics/{MONITORING_HISTOGRAM_METRIC_ID}/histogram-timeseries">client.data.monitoring.metrics.<a href="./monitoring/metrics.py">get_histogram_timeseries</a>(monitoring_histogram_metric_id, \*\*<a href="../../types/data/monitoring/metric_get_histogram_timeseries_params.py">params</a>) -> <a href="../../types/data/monitoring/metric_get_histogram_timeseries_response.py">MetricGetHistogramTimeseriesResponse</a></code>
- <code title="get /data/v1/monitoring/metrics/{MONITORING_METRIC_ID}/timeseries">client.data.monitoring.metrics.<a href="./monitoring/metrics.py">get_timeseries</a>(monitoring_metric_id, \*\*<a href="../../types/data/monitoring/metric_get_timeseries_params.py">params</a>) -> <a href="../../types/data/monitoring/metric_get_timeseries_response.py">MetricGetTimeseriesResponse</a></code>

## Errors

Types:

```python
from mux_python.types.data import ErrorsResponse
```

Methods:

- <code title="get /data/v1/errors">client.data.errors.<a href="./errors.py">list</a>(\*\*<a href="../../types/data/error_list_params.py">params</a>) -> <a href="../../types/data/errors_response.py">ErrorsResponse</a></code>

## Exports

Types:

```python
from mux_python.types.data import VideoViewExportsResponse
```

Methods:

- <code title="get /data/v1/exports/views">client.data.exports.<a href="./exports.py">list_video_views</a>() -> <a href="../../types/data/video_view_exports_response.py">VideoViewExportsResponse</a></code>

## Incidents

Types:

```python
from mux_python.types.data import (
    Incident,
    IncidentBreakdown,
    IncidentNotification,
    IncidentNotificationRule,
    IncidentResponse,
    NotificationRule,
)
```

Methods:

- <code title="get /data/v1/incidents/{INCIDENT_ID}">client.data.incidents.<a href="./incidents.py">retrieve</a>(incident_id) -> <a href="../../types/data/incident_response.py">IncidentResponse</a></code>
- <code title="get /data/v1/incidents">client.data.incidents.<a href="./incidents.py">list</a>(\*\*<a href="../../types/data/incident_list_params.py">params</a>) -> <a href="../../types/data/incident.py">SyncBasePage[Incident]</a></code>
- <code title="get /data/v1/incidents/{INCIDENT_ID}/related">client.data.incidents.<a href="./incidents.py">list_related</a>(incident_id, \*\*<a href="../../types/data/incident_list_related_params.py">params</a>) -> <a href="../../types/data/incident.py">SyncBasePage[Incident]</a></code>

## Metrics

Types:

```python
from mux_python.types.data import (
    AllMetricValuesResponse,
    BreakdownValue,
    InsightsResponse,
    MetricTimeseriesDataResponse,
    OverallValuesResponse,
)
```

Methods:

- <code title="get /data/v1/metrics/comparison">client.data.metrics.<a href="./metrics.py">list</a>(\*\*<a href="../../types/data/metric_list_params.py">params</a>) -> <a href="../../types/data/all_metric_values_response.py">AllMetricValuesResponse</a></code>
- <code title="get /data/v1/metrics/{METRIC_ID}/insights">client.data.metrics.<a href="./metrics.py">get_insights</a>(metric_id, \*\*<a href="../../types/data/metric_get_insights_params.py">params</a>) -> <a href="../../types/data/insights_response.py">InsightsResponse</a></code>
- <code title="get /data/v1/metrics/{METRIC_ID}/overall">client.data.metrics.<a href="./metrics.py">get_overall_values</a>(metric_id, \*\*<a href="../../types/data/metric_get_overall_values_params.py">params</a>) -> <a href="../../types/data/overall_values_response.py">OverallValuesResponse</a></code>
- <code title="get /data/v1/metrics/{METRIC_ID}/timeseries">client.data.metrics.<a href="./metrics.py">get_timeseries</a>(metric_id, \*\*<a href="../../types/data/metric_get_timeseries_params.py">params</a>) -> <a href="../../types/data/metric_timeseries_data_response.py">MetricTimeseriesDataResponse</a></code>
- <code title="get /data/v1/metrics/{METRIC_ID}/breakdown">client.data.metrics.<a href="./metrics.py">list_breakdown_values</a>(metric_id, \*\*<a href="../../types/data/metric_list_breakdown_values_params.py">params</a>) -> <a href="../../types/data/breakdown_value.py">SyncBasePage[BreakdownValue]</a></code>

## SubviewMetrics

Types:

```python
from mux_python.types.data import (
    SubviewBreakdownTimeseriesDatapoint,
    SubviewBreakdownTimeseriesResponse,
    SubviewBreakdownValue,
    SubviewBreakdownValuesResponse,
    SubviewComparisonGroup,
    SubviewComparisonValuesResponse,
    SubviewDimensionValue,
    SubviewDimensionValuesResponse,
    SubviewDimensionsResponse,
    SubviewOverallValuesResponse,
)
```

Methods:

- <code title="get /data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/breakdown-timeseries">client.data.subview_metrics.<a href="./subview_metrics.py">get_breakdown_timeseries</a>(metric_id, subview_type, \*\*<a href="../../types/data/subview_metric_get_breakdown_timeseries_params.py">params</a>) -> <a href="../../types/data/subview_breakdown_timeseries_response.py">SubviewBreakdownTimeseriesResponse</a></code>
- <code title="get /data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/overall">client.data.subview_metrics.<a href="./subview_metrics.py">get_overall_values</a>(metric_id, subview_type, \*\*<a href="../../types/data/subview_metric_get_overall_values_params.py">params</a>) -> <a href="../../types/data/subview_overall_values_response.py">SubviewOverallValuesResponse</a></code>
- <code title="get /data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/breakdown">client.data.subview_metrics.<a href="./subview_metrics.py">list_breakdown_values</a>(metric_id, subview_type, \*\*<a href="../../types/data/subview_metric_list_breakdown_values_params.py">params</a>) -> <a href="../../types/data/subview_breakdown_value.py">SyncBasePage[SubviewBreakdownValue]</a></code>
- <code title="get /data/v1/subview-metrics/{METRIC_ID}/{SUBVIEW_TYPE}/comparison">client.data.subview_metrics.<a href="./subview_metrics.py">list_comparison_values</a>(metric_id, subview_type, \*\*<a href="../../types/data/subview_metric_list_comparison_values_params.py">params</a>) -> <a href="../../types/data/subview_comparison_values_response.py">SubviewComparisonValuesResponse</a></code>
- <code title="get /data/v1/subview-metrics/{SUBVIEW_TYPE}/dimensions/{DIMENSION_NAME}">client.data.subview_metrics.<a href="./subview_metrics.py">list_dimension_values</a>(subview_type, dimension_name, \*\*<a href="../../types/data/subview_metric_list_dimension_values_params.py">params</a>) -> <a href="../../types/data/subview_dimension_value.py">SyncBasePage[SubviewDimensionValue]</a></code>
- <code title="get /data/v1/subview-metrics/{SUBVIEW_TYPE}/dimensions">client.data.subview_metrics.<a href="./subview_metrics.py">list_dimensions</a>(subview_type) -> <a href="../../types/data/subview_dimensions_response.py">SubviewDimensionsResponse</a></code>

## VideoViews

Types:

```python
from mux_python.types.data import AbridgedVideoView, VideoViewResponse
```

Methods:

- <code title="get /data/v1/video-views/{VIDEO_VIEW_ID}">client.data.video_views.<a href="./video_views.py">retrieve</a>(video_view_id) -> <a href="../../types/data/video_view_response.py">VideoViewResponse</a></code>
- <code title="get /data/v1/video-views">client.data.video_views.<a href="./video_views.py">list</a>(\*\*<a href="../../types/data/video_view_list_params.py">params</a>) -> <a href="../../types/data/abridged_video_view.py">SyncBasePage[AbridgedVideoView]</a></code>

## Annotations

Types:

```python
from mux_python.types.data import (
    Annotation,
    AnnotationInput,
    AnnotationResponse,
    ListAnnotationsResponse,
)
```

Methods:

- <code title="post /data/v1/annotations">client.data.annotations.<a href="./annotations.py">create</a>(\*\*<a href="../../types/data/annotation_create_params.py">params</a>) -> <a href="../../types/data/annotation.py">Annotation</a></code>
- <code title="get /data/v1/annotations/{ANNOTATION_ID}">client.data.annotations.<a href="./annotations.py">retrieve</a>(annotation_id) -> <a href="../../types/data/annotation.py">Annotation</a></code>
- <code title="patch /data/v1/annotations/{ANNOTATION_ID}">client.data.annotations.<a href="./annotations.py">update</a>(annotation_id, \*\*<a href="../../types/data/annotation_update_params.py">params</a>) -> <a href="../../types/data/annotation.py">Annotation</a></code>
- <code title="get /data/v1/annotations">client.data.annotations.<a href="./annotations.py">list</a>(\*\*<a href="../../types/data/annotation_list_params.py">params</a>) -> <a href="../../types/data/annotation.py">SyncBasePage[Annotation]</a></code>
- <code title="delete /data/v1/annotations/{ANNOTATION_ID}">client.data.annotations.<a href="./annotations.py">delete</a>(annotation_id) -> None</code>

## Engagement

Types:

```python
from mux_python.types.data import EngagementHeatmap, EngagementHotspots, Hotspot
```

### Assets

Types:

```python
from mux_python.types.data.engagement import AssetHeatmapResponse, AssetHotspotsResponse
```

Methods:

- <code title="get /data/v1/engagement/assets/{ASSET_ID}/heatmap">client.data.engagement.assets.<a href="./engagement/assets.py">heatmap</a>(asset_id, \*\*<a href="../../types/data/engagement/asset_heatmap_params.py">params</a>) -> <a href="../../types/data/engagement/asset_heatmap_response.py">AssetHeatmapResponse</a></code>
- <code title="get /data/v1/engagement/assets/{ASSET_ID}/hotspots">client.data.engagement.assets.<a href="./engagement/assets.py">hotspots</a>(asset_id, \*\*<a href="../../types/data/engagement/asset_hotspots_params.py">params</a>) -> <a href="../../types/data/engagement/asset_hotspots_response.py">AssetHotspotsResponse</a></code>

### PlaybackIds

Types:

```python
from mux_python.types.data.engagement import PlaybackIdsHeatmapResponse, PlaybackIdsHotspotsResponse
```

Methods:

- <code title="get /data/v1/engagement/playback-ids/{PLAYBACK_ID}/heatmap">client.data.engagement.playback_ids.<a href="./engagement/playback_ids.py">heatmap</a>(playback_id, \*\*<a href="../../types/data/engagement/playback_ids_heatmap_params.py">params</a>) -> <a href="../../types/data/engagement/playback_ids_heatmap_response.py">PlaybackIdsHeatmapResponse</a></code>
- <code title="get /data/v1/engagement/playback-ids/{PLAYBACK_ID}/hotspots">client.data.engagement.playback_ids.<a href="./engagement/playback_ids.py">hotspots</a>(playback_id, \*\*<a href="../../types/data/engagement/playback_ids_hotspots_params.py">params</a>) -> <a href="../../types/data/engagement/playback_ids_hotspots_response.py">PlaybackIdsHotspotsResponse</a></code>

### Videos

Types:

```python
from mux_python.types.data.engagement import VideoHeatmapResponse, VideoHotspotsResponse
```

Methods:

- <code title="get /data/v1/engagement/videos/{VIDEO_ID}/heatmap">client.data.engagement.videos.<a href="./engagement/videos.py">heatmap</a>(video_id, \*\*<a href="../../types/data/engagement/video_heatmap_params.py">params</a>) -> <a href="../../types/data/engagement/video_heatmap_response.py">VideoHeatmapResponse</a></code>
- <code title="get /data/v1/engagement/videos/{VIDEO_ID}/hotspots">client.data.engagement.videos.<a href="./engagement/videos.py">hotspots</a>(video_id, \*\*<a href="../../types/data/engagement/video_hotspots_params.py">params</a>) -> <a href="../../types/data/engagement/video_hotspots_response.py">VideoHotspotsResponse</a></code>
