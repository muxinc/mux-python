# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.data import (
    DimensionValue,
    DimensionsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDimensions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        dimension = client.data.dimensions.list()
        assert_matches_type(DimensionsResponse, dimension, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.data.dimensions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dimension = response.parse()
        assert_matches_type(DimensionsResponse, dimension, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.data.dimensions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dimension = response.parse()
            assert_matches_type(DimensionsResponse, dimension, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_trace_elements(self, client: Mux) -> None:
        dimension = client.data.dimensions.list_trace_elements(
            dimension_id="abcd1234",
        )
        assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    def test_method_list_trace_elements_with_all_params(self, client: Mux) -> None:
        dimension = client.data.dimensions.list_trace_elements(
            dimension_id="abcd1234",
            filters=["string"],
            limit=0,
            metric_filters=["string"],
            order_by="negative_impact",
            order_direction="asc",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    def test_raw_response_list_trace_elements(self, client: Mux) -> None:

        response = client.data.dimensions.with_raw_response.list_trace_elements(
            dimension_id="abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dimension = response.parse()
        assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    def test_streaming_response_list_trace_elements(self, client: Mux) -> None:
        with client.data.dimensions.with_streaming_response.list_trace_elements(
            dimension_id="abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dimension = response.parse()
            assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list_trace_elements(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dimension_id` but received ''"):
            client.data.dimensions.with_raw_response.list_trace_elements(
                dimension_id="",
            )

    @parametrize
    def test_method_list_values(self, client: Mux) -> None:
        dimension = client.data.dimensions.list_values(
            dimension_id="abcd1234",
        )
        assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    def test_method_list_values_with_all_params(self, client: Mux) -> None:
        dimension = client.data.dimensions.list_values(
            dimension_id="abcd1234",
            filters=["string"],
            limit=0,
            metric_filters=["string"],
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    def test_raw_response_list_values(self, client: Mux) -> None:

        response = client.data.dimensions.with_raw_response.list_values(
            dimension_id="abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dimension = response.parse()
        assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    def test_streaming_response_list_values(self, client: Mux) -> None:
        with client.data.dimensions.with_streaming_response.list_values(
            dimension_id="abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dimension = response.parse()
            assert_matches_type(SyncBasePage[DimensionValue], dimension, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list_values(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dimension_id` but received ''"):
            client.data.dimensions.with_raw_response.list_values(
                dimension_id="",
            )


class TestAsyncDimensions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        dimension = await async_client.data.dimensions.list()
        assert_matches_type(DimensionsResponse, dimension, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.data.dimensions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dimension = await response.parse()
        assert_matches_type(DimensionsResponse, dimension, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.data.dimensions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dimension = await response.parse()
            assert_matches_type(DimensionsResponse, dimension, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_trace_elements(self, async_client: AsyncMux) -> None:
        dimension = await async_client.data.dimensions.list_trace_elements(
            dimension_id="abcd1234",
        )
        assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    async def test_method_list_trace_elements_with_all_params(self, async_client: AsyncMux) -> None:
        dimension = await async_client.data.dimensions.list_trace_elements(
            dimension_id="abcd1234",
            filters=["string"],
            limit=0,
            metric_filters=["string"],
            order_by="negative_impact",
            order_direction="asc",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    async def test_raw_response_list_trace_elements(self, async_client: AsyncMux) -> None:

        response = await async_client.data.dimensions.with_raw_response.list_trace_elements(
            dimension_id="abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dimension = await response.parse()
        assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    async def test_streaming_response_list_trace_elements(self, async_client: AsyncMux) -> None:
        async with async_client.data.dimensions.with_streaming_response.list_trace_elements(
            dimension_id="abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dimension = await response.parse()
            assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list_trace_elements(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dimension_id` but received ''"):
            await async_client.data.dimensions.with_raw_response.list_trace_elements(
                dimension_id="",
            )

    @parametrize
    async def test_method_list_values(self, async_client: AsyncMux) -> None:
        dimension = await async_client.data.dimensions.list_values(
            dimension_id="abcd1234",
        )
        assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    async def test_method_list_values_with_all_params(self, async_client: AsyncMux) -> None:
        dimension = await async_client.data.dimensions.list_values(
            dimension_id="abcd1234",
            filters=["string"],
            limit=0,
            metric_filters=["string"],
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    async def test_raw_response_list_values(self, async_client: AsyncMux) -> None:

        response = await async_client.data.dimensions.with_raw_response.list_values(
            dimension_id="abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dimension = await response.parse()
        assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

    @parametrize
    async def test_streaming_response_list_values(self, async_client: AsyncMux) -> None:
        async with async_client.data.dimensions.with_streaming_response.list_values(
            dimension_id="abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dimension = await response.parse()
            assert_matches_type(AsyncBasePage[DimensionValue], dimension, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list_values(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dimension_id` but received ''"):
            await async_client.data.dimensions.with_raw_response.list_values(
                dimension_id="",
            )
