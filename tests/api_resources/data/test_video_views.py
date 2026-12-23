# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.data import AbridgedVideoView, VideoViewResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVideoViews:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        video_view = client.data.video_views.retrieve(
            "abcd1234",
        )
        assert_matches_type(VideoViewResponse, video_view, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.data.video_views.with_raw_response.retrieve(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video_view = response.parse()
        assert_matches_type(VideoViewResponse, video_view, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.data.video_views.with_streaming_response.retrieve(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video_view = response.parse()
            assert_matches_type(VideoViewResponse, video_view, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `video_view_id` but received ''"):
            client.data.video_views.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        video_view = client.data.video_views.list()
        assert_matches_type(SyncBasePage[AbridgedVideoView], video_view, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        video_view = client.data.video_views.list(
            error_id=0,
            filters=["string"],
            limit=0,
            metric_filters=["string"],
            order_direction="asc",
            page=0,
            timeframe=["string"],
            viewer_id="viewer_id",
        )
        assert_matches_type(SyncBasePage[AbridgedVideoView], video_view, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.data.video_views.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video_view = response.parse()
        assert_matches_type(SyncBasePage[AbridgedVideoView], video_view, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.data.video_views.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video_view = response.parse()
            assert_matches_type(SyncBasePage[AbridgedVideoView], video_view, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncVideoViews:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        video_view = await async_client.data.video_views.retrieve(
            "abcd1234",
        )
        assert_matches_type(VideoViewResponse, video_view, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.data.video_views.with_raw_response.retrieve(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video_view = await response.parse()
        assert_matches_type(VideoViewResponse, video_view, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.data.video_views.with_streaming_response.retrieve(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video_view = await response.parse()
            assert_matches_type(VideoViewResponse, video_view, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `video_view_id` but received ''"):
            await async_client.data.video_views.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        video_view = await async_client.data.video_views.list()
        assert_matches_type(AsyncBasePage[AbridgedVideoView], video_view, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        video_view = await async_client.data.video_views.list(
            error_id=0,
            filters=["string"],
            limit=0,
            metric_filters=["string"],
            order_direction="asc",
            page=0,
            timeframe=["string"],
            viewer_id="viewer_id",
        )
        assert_matches_type(AsyncBasePage[AbridgedVideoView], video_view, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.data.video_views.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        video_view = await response.parse()
        assert_matches_type(AsyncBasePage[AbridgedVideoView], video_view, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.data.video_views.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            video_view = await response.parse()
            assert_matches_type(AsyncBasePage[AbridgedVideoView], video_view, path=["response"])

        assert cast(Any, response.is_closed) is True
