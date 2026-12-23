# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncPageWithTimeframe, AsyncPageWithTimeframe
from mux_python.types.video import DeliveryReport

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDeliveryUsage:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        delivery_usage = client.video.delivery_usage.list()
        assert_matches_type(SyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        delivery_usage = client.video.delivery_usage.list(
            asset_id="asset_id",
            limit=0,
            live_stream_id="live_stream_id",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(SyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.delivery_usage.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        delivery_usage = response.parse()
        assert_matches_type(SyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.delivery_usage.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            delivery_usage = response.parse()
            assert_matches_type(SyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDeliveryUsage:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        delivery_usage = await async_client.video.delivery_usage.list()
        assert_matches_type(AsyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        delivery_usage = await async_client.video.delivery_usage.list(
            asset_id="asset_id",
            limit=0,
            live_stream_id="live_stream_id",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(AsyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.delivery_usage.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        delivery_usage = await response.parse()
        assert_matches_type(AsyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.delivery_usage.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            delivery_usage = await response.parse()
            assert_matches_type(AsyncPageWithTimeframe[DeliveryReport], delivery_usage, path=["response"])

        assert cast(Any, response.is_closed) is True
