# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.data.engagement import (
    PlaybackIdsHeatmapResponse,
    PlaybackIdsHotspotsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPlaybackIds:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_heatmap(self, client: Mux) -> None:
        playback_ids = client.data.engagement.playback_ids.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )
        assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

    @parametrize
    def test_method_heatmap_with_all_params(self, client: Mux) -> None:
        playback_ids = client.data.engagement.playback_ids.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
            timeframe=["string"],
        )
        assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

    @parametrize
    def test_raw_response_heatmap(self, client: Mux) -> None:

        response = client.data.engagement.playback_ids.with_raw_response.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_ids = response.parse()
        assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

    @parametrize
    def test_streaming_response_heatmap(self, client: Mux) -> None:
        with client.data.engagement.playback_ids.with_streaming_response.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_ids = response.parse()
            assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_heatmap(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.data.engagement.playback_ids.with_raw_response.heatmap(
                playback_id="",
            )

    @parametrize
    def test_method_hotspots(self, client: Mux) -> None:
        playback_ids = client.data.engagement.playback_ids.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )
        assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

    @parametrize
    def test_method_hotspots_with_all_params(self, client: Mux) -> None:
        playback_ids = client.data.engagement.playback_ids.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
            limit=0,
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

    @parametrize
    def test_raw_response_hotspots(self, client: Mux) -> None:

        response = client.data.engagement.playback_ids.with_raw_response.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_ids = response.parse()
        assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

    @parametrize
    def test_streaming_response_hotspots(self, client: Mux) -> None:
        with client.data.engagement.playback_ids.with_streaming_response.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_ids = response.parse()
            assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_hotspots(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            client.data.engagement.playback_ids.with_raw_response.hotspots(
                playback_id="",
            )


class TestAsyncPlaybackIds:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_heatmap(self, async_client: AsyncMux) -> None:
        playback_ids = await async_client.data.engagement.playback_ids.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )
        assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

    @parametrize
    async def test_method_heatmap_with_all_params(self, async_client: AsyncMux) -> None:
        playback_ids = await async_client.data.engagement.playback_ids.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
            timeframe=["string"],
        )
        assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

    @parametrize
    async def test_raw_response_heatmap(self, async_client: AsyncMux) -> None:

        response = await async_client.data.engagement.playback_ids.with_raw_response.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_ids = await response.parse()
        assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

    @parametrize
    async def test_streaming_response_heatmap(self, async_client: AsyncMux) -> None:
        async with async_client.data.engagement.playback_ids.with_streaming_response.heatmap(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_ids = await response.parse()
            assert_matches_type(PlaybackIdsHeatmapResponse, playback_ids, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_heatmap(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.data.engagement.playback_ids.with_raw_response.heatmap(
                playback_id="",
            )

    @parametrize
    async def test_method_hotspots(self, async_client: AsyncMux) -> None:
        playback_ids = await async_client.data.engagement.playback_ids.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )
        assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

    @parametrize
    async def test_method_hotspots_with_all_params(self, async_client: AsyncMux) -> None:
        playback_ids = await async_client.data.engagement.playback_ids.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
            limit=0,
            order_direction="asc",
            timeframe=["string"],
        )
        assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

    @parametrize
    async def test_raw_response_hotspots(self, async_client: AsyncMux) -> None:

        response = await async_client.data.engagement.playback_ids.with_raw_response.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_ids = await response.parse()
        assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

    @parametrize
    async def test_streaming_response_hotspots(self, async_client: AsyncMux) -> None:
        async with async_client.data.engagement.playback_ids.with_streaming_response.hotspots(
            playback_id="nLp01dgPzELHV6101iHGXmS3Og7lEU01TUDb02kg2Z6mPRs",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_ids = await response.parse()
            assert_matches_type(PlaybackIdsHotspotsResponse, playback_ids, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_hotspots(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `playback_id` but received ''"):
            await async_client.data.engagement.playback_ids.with_raw_response.hotspots(
                playback_id="",
            )
