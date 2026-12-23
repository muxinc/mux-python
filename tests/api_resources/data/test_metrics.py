# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.data import (
    BreakdownValue,
    InsightsResponse,
    OverallValuesResponse,
    AllMetricValuesResponse,
    MetricTimeseriesDataResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMetrics:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        metric = client.data.metrics.list()
        assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        metric = client.data.metrics.list(
            dimension="asn",
            filters=["string"],
            metric_filters=["string"],
            timeframe=["string"],
            value="value",
        )
        assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.data.metrics.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.data.metrics.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_insights(self, client: Mux) -> None:
        metric = client.data.metrics.get_insights(
            metric_id="video_startup_time",
        )
        assert_matches_type(InsightsResponse, metric, path=["response"])

    @parametrize
    def test_method_get_insights_with_all_params(self, client: Mux) -> None:
        metric = client.data.metrics.get_insights(
            metric_id="video_startup_time",
            filters=["string"],
            measurement="95th",
            metric_filters=["string"],
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(InsightsResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_insights(self, client: Mux) -> None:

        response = client.data.metrics.with_raw_response.get_insights(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(InsightsResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_insights(self, client: Mux) -> None:
        with client.data.metrics.with_streaming_response.get_insights(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(InsightsResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_overall_values(self, client: Mux) -> None:
        metric = client.data.metrics.get_overall_values(
            metric_id="video_startup_time",
        )
        assert_matches_type(OverallValuesResponse, metric, path=["response"])

    @parametrize
    def test_method_get_overall_values_with_all_params(self, client: Mux) -> None:
        metric = client.data.metrics.get_overall_values(
            metric_id="video_startup_time",
            filters=["string"],
            measurement="95th",
            metric_filters=["string"],
            timeframe=["string"],
        )
        assert_matches_type(OverallValuesResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_overall_values(self, client: Mux) -> None:

        response = client.data.metrics.with_raw_response.get_overall_values(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(OverallValuesResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_overall_values(self, client: Mux) -> None:
        with client.data.metrics.with_streaming_response.get_overall_values(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(OverallValuesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_timeseries(self, client: Mux) -> None:
        metric = client.data.metrics.get_timeseries(
            metric_id="video_startup_time",
        )
        assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

    @parametrize
    def test_method_get_timeseries_with_all_params(self, client: Mux) -> None:
        metric = client.data.metrics.get_timeseries(
            metric_id="video_startup_time",
            filters=["string"],
            group_by="minute",
            measurement="95th",
            metric_filters=["string"],
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

    @parametrize
    def test_raw_response_get_timeseries(self, client: Mux) -> None:

        response = client.data.metrics.with_raw_response.get_timeseries(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

    @parametrize
    def test_streaming_response_get_timeseries(self, client: Mux) -> None:
        with client.data.metrics.with_streaming_response.get_timeseries(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_breakdown_values(self, client: Mux) -> None:
        metric = client.data.metrics.list_breakdown_values(
            metric_id="video_startup_time",
        )
        assert_matches_type(SyncBasePage[BreakdownValue], metric, path=["response"])

    @parametrize
    def test_method_list_breakdown_values_with_all_params(self, client: Mux) -> None:
        metric = client.data.metrics.list_breakdown_values(
            metric_id="video_startup_time",
            filters=["string"],
            group_by="asn",
            limit=0,
            measurement="95th",
            metric_filters=["string"],
            order_by="negative_impact",
            order_direction="asc",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(SyncBasePage[BreakdownValue], metric, path=["response"])

    @parametrize
    def test_raw_response_list_breakdown_values(self, client: Mux) -> None:

        response = client.data.metrics.with_raw_response.list_breakdown_values(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = response.parse()
        assert_matches_type(SyncBasePage[BreakdownValue], metric, path=["response"])

    @parametrize
    def test_streaming_response_list_breakdown_values(self, client: Mux) -> None:
        with client.data.metrics.with_streaming_response.list_breakdown_values(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = response.parse()
            assert_matches_type(SyncBasePage[BreakdownValue], metric, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncMetrics:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.list()
        assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.list(
            dimension="asn",
            filters=["string"],
            metric_filters=["string"],
            timeframe=["string"],
            value="value",
        )
        assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.data.metrics.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.data.metrics.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(AllMetricValuesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_insights(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.get_insights(
            metric_id="video_startup_time",
        )
        assert_matches_type(InsightsResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_insights_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.get_insights(
            metric_id="video_startup_time",
            filters=["string"],
            measurement="95th",
            metric_filters=["string"],
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(InsightsResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_insights(self, async_client: AsyncMux) -> None:

        response = await async_client.data.metrics.with_raw_response.get_insights(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(InsightsResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_insights(self, async_client: AsyncMux) -> None:
        async with async_client.data.metrics.with_streaming_response.get_insights(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(InsightsResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_overall_values(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.get_overall_values(
            metric_id="video_startup_time",
        )
        assert_matches_type(OverallValuesResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_overall_values_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.get_overall_values(
            metric_id="video_startup_time",
            filters=["string"],
            measurement="95th",
            metric_filters=["string"],
            timeframe=["string"],
        )
        assert_matches_type(OverallValuesResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_overall_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.metrics.with_raw_response.get_overall_values(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(OverallValuesResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_overall_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.metrics.with_streaming_response.get_overall_values(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(OverallValuesResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_timeseries(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.get_timeseries(
            metric_id="video_startup_time",
        )
        assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

    @parametrize
    async def test_method_get_timeseries_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.get_timeseries(
            metric_id="video_startup_time",
            filters=["string"],
            group_by="minute",
            measurement="95th",
            metric_filters=["string"],
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

    @parametrize
    async def test_raw_response_get_timeseries(self, async_client: AsyncMux) -> None:

        response = await async_client.data.metrics.with_raw_response.get_timeseries(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_timeseries(self, async_client: AsyncMux) -> None:
        async with async_client.data.metrics.with_streaming_response.get_timeseries(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(MetricTimeseriesDataResponse, metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_breakdown_values(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.list_breakdown_values(
            metric_id="video_startup_time",
        )
        assert_matches_type(AsyncBasePage[BreakdownValue], metric, path=["response"])

    @parametrize
    async def test_method_list_breakdown_values_with_all_params(self, async_client: AsyncMux) -> None:
        metric = await async_client.data.metrics.list_breakdown_values(
            metric_id="video_startup_time",
            filters=["string"],
            group_by="asn",
            limit=0,
            measurement="95th",
            metric_filters=["string"],
            order_by="negative_impact",
            order_direction="asc",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(AsyncBasePage[BreakdownValue], metric, path=["response"])

    @parametrize
    async def test_raw_response_list_breakdown_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.metrics.with_raw_response.list_breakdown_values(
            metric_id="video_startup_time",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        metric = await response.parse()
        assert_matches_type(AsyncBasePage[BreakdownValue], metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_breakdown_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.metrics.with_streaming_response.list_breakdown_values(
            metric_id="video_startup_time",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            metric = await response.parse()
            assert_matches_type(AsyncBasePage[BreakdownValue], metric, path=["response"])

        assert cast(Any, response.is_closed) is True
