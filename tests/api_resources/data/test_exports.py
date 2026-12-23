# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.data import VideoViewExportsResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestExports:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list_video_views(self, client: Mux) -> None:
        export = client.data.exports.list_video_views()
        assert_matches_type(VideoViewExportsResponse, export, path=["response"])

    @parametrize
    def test_raw_response_list_video_views(self, client: Mux) -> None:

        response = client.data.exports.with_raw_response.list_video_views()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        export = response.parse()
        assert_matches_type(VideoViewExportsResponse, export, path=["response"])

    @parametrize
    def test_streaming_response_list_video_views(self, client: Mux) -> None:
        with client.data.exports.with_streaming_response.list_video_views() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            export = response.parse()
            assert_matches_type(VideoViewExportsResponse, export, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncExports:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list_video_views(self, async_client: AsyncMux) -> None:
        export = await async_client.data.exports.list_video_views()
        assert_matches_type(VideoViewExportsResponse, export, path=["response"])

    @parametrize
    async def test_raw_response_list_video_views(self, async_client: AsyncMux) -> None:

        response = await async_client.data.exports.with_raw_response.list_video_views()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        export = await response.parse()
        assert_matches_type(VideoViewExportsResponse, export, path=["response"])

    @parametrize
    async def test_streaming_response_list_video_views(self, async_client: AsyncMux) -> None:
        async with async_client.data.exports.with_streaming_response.list_video_views() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            export = await response.parse()
            assert_matches_type(VideoViewExportsResponse, export, path=["response"])

        assert cast(Any, response.is_closed) is True
