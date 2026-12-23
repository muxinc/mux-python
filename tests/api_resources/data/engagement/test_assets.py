# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.data.engagement import (
    AssetHeatmapResponse,
    AssetHotspotsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAssets:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_heatmap(self, client: Mux) -> None:
        asset = client.data.engagement.assets.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )
        assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

    @parametrize
    def test_method_heatmap_with_all_params(self, client: Mux) -> None:
        asset = client.data.engagement.assets.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
            timeframe=["string"],
        )
        assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

    @parametrize
    def test_raw_response_heatmap(self, client: Mux) -> None:

        response = client.data.engagement.assets.with_raw_response.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

    @parametrize
    def test_streaming_response_heatmap(self, client: Mux) -> None:
        with client.data.engagement.assets.with_streaming_response.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_heatmap(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.data.engagement.assets.with_raw_response.heatmap(
                asset_id="",
            )

    @parametrize
    def test_method_hotspots(self, client: Mux) -> None:
        asset = client.data.engagement.assets.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )
        assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

    @parametrize
    def test_method_hotspots_with_all_params(self, client: Mux) -> None:
        asset = client.data.engagement.assets.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
            limit=0,
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

    @parametrize
    def test_raw_response_hotspots(self, client: Mux) -> None:

        response = client.data.engagement.assets.with_raw_response.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = response.parse()
        assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

    @parametrize
    def test_streaming_response_hotspots(self, client: Mux) -> None:
        with client.data.engagement.assets.with_streaming_response.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = response.parse()
            assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_hotspots(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            client.data.engagement.assets.with_raw_response.hotspots(
                asset_id="",
            )


class TestAsyncAssets:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_heatmap(self, async_client: AsyncMux) -> None:
        asset = await async_client.data.engagement.assets.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )
        assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

    @parametrize
    async def test_method_heatmap_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.data.engagement.assets.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
            timeframe=["string"],
        )
        assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

    @parametrize
    async def test_raw_response_heatmap(self, async_client: AsyncMux) -> None:

        response = await async_client.data.engagement.assets.with_raw_response.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

    @parametrize
    async def test_streaming_response_heatmap(self, async_client: AsyncMux) -> None:
        async with async_client.data.engagement.assets.with_streaming_response.heatmap(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AssetHeatmapResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_heatmap(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.data.engagement.assets.with_raw_response.heatmap(
                asset_id="",
            )

    @parametrize
    async def test_method_hotspots(self, async_client: AsyncMux) -> None:
        asset = await async_client.data.engagement.assets.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )
        assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

    @parametrize
    async def test_method_hotspots_with_all_params(self, async_client: AsyncMux) -> None:
        asset = await async_client.data.engagement.assets.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
            limit=0,
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

    @parametrize
    async def test_raw_response_hotspots(self, async_client: AsyncMux) -> None:

        response = await async_client.data.engagement.assets.with_raw_response.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        asset = await response.parse()
        assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

    @parametrize
    async def test_streaming_response_hotspots(self, async_client: AsyncMux) -> None:
        async with async_client.data.engagement.assets.with_streaming_response.hotspots(
            asset_id="rmp7fvw5lPD01l8PZ2aN74js84XrTWxHy",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            asset = await response.parse()
            assert_matches_type(AssetHotspotsResponse, asset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_hotspots(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `asset_id` but received ''"):
            await async_client.data.engagement.assets.with_raw_response.hotspots(
                asset_id="",
            )
