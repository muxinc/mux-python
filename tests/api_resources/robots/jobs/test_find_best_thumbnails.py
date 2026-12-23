# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.robots.jobs import (
    FindBestThumbnailsJob,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFindBestThumbnails:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        find_best_thumbnail = client.robots.jobs.find_best_thumbnails.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        find_best_thumbnail = client.robots.jobs.find_best_thumbnails.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "max_thumbnails": 5,
                "output_steering": {
                    "audience": "x",
                    "campaign_style": "x",
                    "looking_for": "x",
                    "scope": {
                        "end_time": 1,
                        "start_time": 0,
                    },
                    "scoring_priorities": ["focus"],
                    "selection_strategy": "face_or_action",
                },
                "update_asset_thumbnail": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.robots.jobs.find_best_thumbnails.with_raw_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        find_best_thumbnail = response.parse()
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.robots.jobs.find_best_thumbnails.with_streaming_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            find_best_thumbnail = response.parse()
            assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        find_best_thumbnail = client.robots.jobs.find_best_thumbnails.retrieve(
            "x",
        )
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.robots.jobs.find_best_thumbnails.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        find_best_thumbnail = response.parse()
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.robots.jobs.find_best_thumbnails.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            find_best_thumbnail = response.parse()
            assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            client.robots.jobs.find_best_thumbnails.with_raw_response.retrieve(
                "",
            )


class TestAsyncFindBestThumbnails:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        find_best_thumbnail = await async_client.robots.jobs.find_best_thumbnails.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        find_best_thumbnail = await async_client.robots.jobs.find_best_thumbnails.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "max_thumbnails": 5,
                "output_steering": {
                    "audience": "x",
                    "campaign_style": "x",
                    "looking_for": "x",
                    "scope": {
                        "end_time": 1,
                        "start_time": 0,
                    },
                    "scoring_priorities": ["focus"],
                    "selection_strategy": "face_or_action",
                },
                "update_asset_thumbnail": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.find_best_thumbnails.with_raw_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        find_best_thumbnail = await response.parse()
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.find_best_thumbnails.with_streaming_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            find_best_thumbnail = await response.parse()
            assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        find_best_thumbnail = await async_client.robots.jobs.find_best_thumbnails.retrieve(
            "x",
        )
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.find_best_thumbnails.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        find_best_thumbnail = await response.parse()
        assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.find_best_thumbnails.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            find_best_thumbnail = await response.parse()
            assert_matches_type(FindBestThumbnailsJob, find_best_thumbnail, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            await async_client.robots.jobs.find_best_thumbnails.with_raw_response.retrieve(
                "",
            )
