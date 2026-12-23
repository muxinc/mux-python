# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.data.monitoring import (
    MetricListResponse,
    MetricGetBreakdownResponse,
    MetricGetTimeseriesResponse,
    MetricGetBreakdownTimeseriesResponse,
    MetricGetHistogramTimeseriesResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMetrics:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.list()
        assert_matches_type(MetricListResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.data.monitoring.metrics.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricListResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.data.monitoring.metrics.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_breakdown(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
        )
        assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

    @parametrize
    def test_method_get_breakdown_with_all_params(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
            dimension="asn",
            filters=["string"],
            order_by="negative_impact",
            order_direction="asc",
            timestamp=0,
        )
        assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_breakdown(self, client: Mux) -> None:

        response = client.data.monitoring.metrics.with_raw_response.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_breakdown(self, client: Mux) -> None:
        with client.data.monitoring.metrics.with_streaming_response.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_breakdown_timeseries(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )
        assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_method_get_breakdown_timeseries_with_all_params(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
            dimension="asn",
            filters=["string"],
            limit=0,
            order_by="negative_impact",
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_breakdown_timeseries(self, client: Mux) -> None:

        response = client.data.monitoring.metrics.with_raw_response.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_breakdown_timeseries(self, client: Mux) -> None:
        with client.data.monitoring.metrics.with_streaming_response.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_histogram_timeseries(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
        )
        assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_method_get_histogram_timeseries_with_all_params(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
            filters=["string"],
        )
        assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_histogram_timeseries(self, client: Mux) -> None:

        response = client.data.monitoring.metrics.with_raw_response.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_histogram_timeseries(self, client: Mux) -> None:
        with client.data.monitoring.metrics.with_streaming_response.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_timeseries(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )
        assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_method_get_timeseries_with_all_params(self, client: Mux) -> None:
        metric = client.data.monitoring.metrics.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
            filters=["string"],
            timestamp=0,
        )
        assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_timeseries(self, client: Mux) -> None:

        response = client.data.monitoring.metrics.with_raw_response.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_timeseries(self, client: Mux) -> None:
        with client.data.monitoring.metrics.with_streaming_response.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncMetrics:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.list()
        assert_matches_type(MetricListResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.data.monitoring.metrics.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricListResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.data.monitoring.metrics.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricListResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_breakdown(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
        )
        assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_breakdown_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
            dimension="asn",
            filters=["string"],
            order_by="negative_impact",
            order_direction="asc",
            timestamp=0,
        )
        assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_breakdown(self, async_client: AsyncMux) -> None:

        response = await async_client.data.monitoring.metrics.with_raw_response.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_breakdown(self, async_client: AsyncMux) -> None:
        async with async_client.data.monitoring.metrics.with_streaming_response.get_breakdown(
            monitoring_metric_id="current-concurrent-viewers",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricGetBreakdownResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_breakdown_timeseries(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )
        assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_breakdown_timeseries_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
            dimension="asn",
            filters=["string"],
            limit=0,
            order_by="negative_impact",
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_breakdown_timeseries(self, async_client: AsyncMux) -> None:

        response = await async_client.data.monitoring.metrics.with_raw_response.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_breakdown_timeseries(self, async_client: AsyncMux) -> None:
        async with async_client.data.monitoring.metrics.with_streaming_response.get_breakdown_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricGetBreakdownTimeseriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_histogram_timeseries(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
        )
        assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_histogram_timeseries_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
            filters=["string"],
        )
        assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_histogram_timeseries(self, async_client: AsyncMux) -> None:

        response = await async_client.data.monitoring.metrics.with_raw_response.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_histogram_timeseries(self, async_client: AsyncMux) -> None:
        async with async_client.data.monitoring.metrics.with_streaming_response.get_histogram_timeseries(
            monitoring_histogram_metric_id="video-startup-time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricGetHistogramTimeseriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_timeseries(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )
        assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_timeseries_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.monitoring.metrics.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
            filters=["string"],
            timestamp=0,
        )
        assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_timeseries(self, async_client: AsyncMux) -> None:

        response = await async_client.data.monitoring.metrics.with_raw_response.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_timeseries(self, async_client: AsyncMux) -> None:
        async with async_client.data.monitoring.metrics.with_streaming_response.get_timeseries(
            monitoring_metric_id="current-concurrent-viewers",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricGetTimeseriesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True
