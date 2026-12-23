# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.data import MonitoringListDimensionsResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMonitoring:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list_dimensions(self, client: Mux) -> None:
        monitoring = client.data.monitoring.list_dimensions()
        assert_matches_type(MonitoringListDimensionsResponse, monitoring, path=["response"])

    @parametrize
    def test_raw_response_list_dimensions(self, client: Mux) -> None:

        response = client.data.monitoring.with_raw_response.list_dimensions()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        monitoring = response.parse()
        assert_matches_type(MonitoringListDimensionsResponse, monitoring, path=["response"])

    @parametrize
    def test_streaming_response_list_dimensions(self, client: Mux) -> None:
        with client.data.monitoring.with_streaming_response.list_dimensions() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            monitoring = response.parse()
            assert_matches_type(MonitoringListDimensionsResponse, monitoring, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncMonitoring:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list_dimensions(self, async_client: AsyncMux) -> None:
        monitoring = await async_client.data.monitoring.list_dimensions()
        assert_matches_type(MonitoringListDimensionsResponse, monitoring, path=["response"])

    @parametrize
    async def test_raw_response_list_dimensions(self, async_client: AsyncMux) -> None:

        response = await async_client.data.monitoring.with_raw_response.list_dimensions()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        monitoring = await response.parse()
        assert_matches_type(MonitoringListDimensionsResponse, monitoring, path=["response"])

    @parametrize
    async def test_streaming_response_list_dimensions(self, async_client: AsyncMux) -> None:
        async with async_client.data.monitoring.with_streaming_response.list_dimensions() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            monitoring = await response.parse()
            assert_matches_type(MonitoringListDimensionsResponse, monitoring, path=["response"])

        assert cast(Any, response.is_closed) is True
