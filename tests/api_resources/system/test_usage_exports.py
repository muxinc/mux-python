# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.system import UsageExportsResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUsageExports:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        usage_export = client.system.usage_exports.list()
        assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        usage_export = client.system.usage_exports.list(
            download_url_ttl=1,
            limit=0,
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.system.usage_exports.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        usage_export = response.parse()
        assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.system.usage_exports.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            usage_export = response.parse()
            assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncUsageExports:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        usage_export = await async_client.system.usage_exports.list()
        assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        usage_export = await async_client.system.usage_exports.list(
            download_url_ttl=1,
            limit=0,
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.system.usage_exports.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        usage_export = await response.parse()
        assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.system.usage_exports.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            usage_export = await response.parse()
            assert_matches_type(UsageExportsResponse, usage_export, path=["response"])

        assert cast(Any, response.is_closed) is True
