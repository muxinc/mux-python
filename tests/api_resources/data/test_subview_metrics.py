# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.data import (
    SubviewBreakdownValue,
    SubviewDimensionValue,
    SubviewDimensionsResponse,
    SubviewOverallValuesResponse,
    SubviewComparisonValuesResponse,
    SubviewBreakdownTimeseriesResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSubviewMetrics:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_get_breakdown_timeseries(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
        )
        assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

    @parametrize
    def test_method_get_breakdown_timeseries_with_all_params(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
            breakdown_value_limit=100,
            filters=["string"],
            group_by=["video_source_bitrate"],
            time_granularity="hour",
            timeframe=["string"],
        )
        assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

    @parametrize
    def test_raw_response_get_breakdown_timeseries(self, client: Mux) -> None:

        response = client.data.subview_metrics.with_raw_response.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = response.parse()
        assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

    @parametrize
    def test_streaming_response_get_breakdown_timeseries(self, client: Mux) -> None:
        with client.data.subview_metrics.with_streaming_response.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = response.parse()
            assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get_overall_values(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
        )
        assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

    @parametrize
    def test_method_get_overall_values_with_all_params(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
            filters=["string"],
            timeframe=["string"],
        )
        assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

    @parametrize
    def test_raw_response_get_overall_values(self, client: Mux) -> None:

        response = client.data.subview_metrics.with_raw_response.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = response.parse()
        assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

    @parametrize
    def test_streaming_response_get_overall_values(self, client: Mux) -> None:
        with client.data.subview_metrics.with_streaming_response.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = response.parse()
            assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_breakdown_values(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
        )
        assert_matches_type(SyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

    @parametrize
    def test_method_list_breakdown_values_with_all_params(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
            filters=["string"],
            group_by=["video_source_bitrate"],
            limit=100,
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(SyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

    @parametrize
    def test_raw_response_list_breakdown_values(self, client: Mux) -> None:

        response = client.data.subview_metrics.with_raw_response.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = response.parse()
        assert_matches_type(SyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

    @parametrize
    def test_streaming_response_list_breakdown_values(self, client: Mux) -> None:
        with client.data.subview_metrics.with_streaming_response.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = response.parse()
            assert_matches_type(SyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_comparison_values(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
        )
        assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

    @parametrize
    def test_method_list_comparison_values_with_all_params(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
            breakdown_value_limit=100,
            filters=["string"],
            group_by=["video_source_bitrate"],
            timeframe=["string"],
        )
        assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

    @parametrize
    def test_raw_response_list_comparison_values(self, client: Mux) -> None:

        response = client.data.subview_metrics.with_raw_response.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = response.parse()
        assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

    @parametrize
    def test_streaming_response_list_comparison_values(self, client: Mux) -> None:
        with client.data.subview_metrics.with_streaming_response.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = response.parse()
            assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_dimension_values(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
        )
        assert_matches_type(SyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

    @parametrize
    def test_method_list_dimension_values_with_all_params(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
            filters=["string"],
            limit=250,
            order_by="playing_time",
            order_direction="asc",
            page=0,
            query="query",
            timeframe=["string"],
        )
        assert_matches_type(SyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

    @parametrize
    def test_raw_response_list_dimension_values(self, client: Mux) -> None:

        response = client.data.subview_metrics.with_raw_response.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = response.parse()
        assert_matches_type(SyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

    @parametrize
    def test_streaming_response_list_dimension_values(self, client: Mux) -> None:
        with client.data.subview_metrics.with_streaming_response.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = response.parse()
            assert_matches_type(SyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list_dimension_values(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dimension_name` but received ''"):
            client.data.subview_metrics.with_raw_response.list_dimension_values(
                subview_type="rendition",
                dimension_name="",
            )

    @parametrize
    def test_method_list_dimensions(self, client: Mux) -> None:
        subview_metric = client.data.subview_metrics.list_dimensions(
            "rendition",
        )
        assert_matches_type(SubviewDimensionsResponse, subview_metric, path=["response"])

    @parametrize
    def test_raw_response_list_dimensions(self, client: Mux) -> None:

        response = client.data.subview_metrics.with_raw_response.list_dimensions(
            "rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = response.parse()
        assert_matches_type(SubviewDimensionsResponse, subview_metric, path=["response"])

    @parametrize
    def test_streaming_response_list_dimensions(self, client: Mux) -> None:
        with client.data.subview_metrics.with_streaming_response.list_dimensions(
            "rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = response.parse()
            assert_matches_type(SubviewDimensionsResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSubviewMetrics:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_get_breakdown_timeseries(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
        )
        assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_method_get_breakdown_timeseries_with_all_params(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
            breakdown_value_limit=100,
            filters=["string"],
            group_by=["video_source_bitrate"],
            time_granularity="hour",
            timeframe=["string"],
        )
        assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_raw_response_get_breakdown_timeseries(self, async_client: AsyncMux) -> None:

        response = await async_client.data.subview_metrics.with_raw_response.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = await response.parse()
        assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_breakdown_timeseries(self, async_client: AsyncMux) -> None:
        async with async_client.data.subview_metrics.with_streaming_response.get_breakdown_timeseries(
            metric_id="playing_time",
            subview_type="rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = await response.parse()
            assert_matches_type(SubviewBreakdownTimeseriesResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get_overall_values(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
        )
        assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_method_get_overall_values_with_all_params(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
            filters=["string"],
            timeframe=["string"],
        )
        assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_raw_response_get_overall_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.subview_metrics.with_raw_response.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = await response.parse()
        assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_streaming_response_get_overall_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.subview_metrics.with_streaming_response.get_overall_values(
            metric_id="playing_time",
            subview_type="rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = await response.parse()
            assert_matches_type(SubviewOverallValuesResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_breakdown_values(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
        )
        assert_matches_type(AsyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

    @parametrize
    async def test_method_list_breakdown_values_with_all_params(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
            filters=["string"],
            group_by=["video_source_bitrate"],
            limit=100,
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(AsyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

    @parametrize
    async def test_raw_response_list_breakdown_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.subview_metrics.with_raw_response.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = await response.parse()
        assert_matches_type(AsyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_breakdown_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.subview_metrics.with_streaming_response.list_breakdown_values(
            metric_id="playing_time",
            subview_type="rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = await response.parse()
            assert_matches_type(AsyncBasePage[SubviewBreakdownValue], subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_comparison_values(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
        )
        assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_method_list_comparison_values_with_all_params(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
            breakdown_value_limit=100,
            filters=["string"],
            group_by=["video_source_bitrate"],
            timeframe=["string"],
        )
        assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_raw_response_list_comparison_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.subview_metrics.with_raw_response.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = await response.parse()
        assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_comparison_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.subview_metrics.with_streaming_response.list_comparison_values(
            metric_id="playing_time",
            subview_type="rendition",
            dimension="dimension",
            values=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = await response.parse()
            assert_matches_type(SubviewComparisonValuesResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_dimension_values(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
        )
        assert_matches_type(AsyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

    @parametrize
    async def test_method_list_dimension_values_with_all_params(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
            filters=["string"],
            limit=250,
            order_by="playing_time",
            order_direction="asc",
            page=0,
            query="query",
            timeframe=["string"],
        )
        assert_matches_type(AsyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

    @parametrize
    async def test_raw_response_list_dimension_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.subview_metrics.with_raw_response.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = await response.parse()
        assert_matches_type(AsyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_dimension_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.subview_metrics.with_streaming_response.list_dimension_values(
            subview_type="rendition",
            dimension_name="country",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = await response.parse()
            assert_matches_type(AsyncBasePage[SubviewDimensionValue], subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list_dimension_values(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dimension_name` but received ''"):
            await async_client.data.subview_metrics.with_raw_response.list_dimension_values(
                subview_type="rendition",
                dimension_name="",
            )

    @parametrize
    async def test_method_list_dimensions(self, async_client: AsyncMux) -> None:
        subview_metric = await async_client.data.subview_metrics.list_dimensions(
            "rendition",
        )
        assert_matches_type(SubviewDimensionsResponse, subview_metric, path=["response"])

    @parametrize
    async def test_raw_response_list_dimensions(self, async_client: AsyncMux) -> None:

        response = await async_client.data.subview_metrics.with_raw_response.list_dimensions(
            "rendition",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        subview_metric = await response.parse()
        assert_matches_type(SubviewDimensionsResponse, subview_metric, path=["response"])

    @parametrize
    async def test_streaming_response_list_dimensions(self, async_client: AsyncMux) -> None:
        async with async_client.data.subview_metrics.with_streaming_response.list_dimensions(
            "rendition",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            subview_metric = await response.parse()
            assert_matches_type(SubviewDimensionsResponse, subview_metric, path=["response"])

        assert cast(Any, response.is_closed) is True
