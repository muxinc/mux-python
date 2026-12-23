# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.robots.jobs import SummarizeJob

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSummarize:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        summarize = client.robots.jobs.summarize.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        summarize = client.robots.jobs.summarize.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "description_length": 1,
                "language_code": "x",
                "output_language_code": "x",
                "output_steering": {
                    "audience": "Product marketers",
                    "brand_terms": ["Mux", "Robots"],
                    "scope": {
                        "end_time": 180,
                        "start_time": 30,
                    },
                    "summary_style": "concise",
                    "tag_taxonomy": {
                        "allow_other": True,
                        "values": [
                            {
                                "label": "x",
                                "aliases": ["x"],
                                "description": "x",
                            }
                        ],
                        "name": "x",
                    },
                },
                "tag_count": 10,
                "title_length": 1,
                "tone": "neutral",
                "update_asset_meta": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.robots.jobs.summarize.with_raw_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        summarize = response.parse()
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.robots.jobs.summarize.with_streaming_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            summarize = response.parse()
            assert_matches_type(SummarizeJob, summarize, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        summarize = client.robots.jobs.summarize.retrieve(
            "x",
        )
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.robots.jobs.summarize.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        summarize = response.parse()
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.robots.jobs.summarize.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            summarize = response.parse()
            assert_matches_type(SummarizeJob, summarize, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            client.robots.jobs.summarize.with_raw_response.retrieve(
                "",
            )


class TestAsyncSummarize:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        summarize = await async_client.robots.jobs.summarize.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        summarize = await async_client.robots.jobs.summarize.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "description_length": 1,
                "language_code": "x",
                "output_language_code": "x",
                "output_steering": {
                    "audience": "Product marketers",
                    "brand_terms": ["Mux", "Robots"],
                    "scope": {
                        "end_time": 180,
                        "start_time": 30,
                    },
                    "summary_style": "concise",
                    "tag_taxonomy": {
                        "allow_other": True,
                        "values": [
                            {
                                "label": "x",
                                "aliases": ["x"],
                                "description": "x",
                            }
                        ],
                        "name": "x",
                    },
                },
                "tag_count": 10,
                "title_length": 1,
                "tone": "neutral",
                "update_asset_meta": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.summarize.with_raw_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        summarize = await response.parse()
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.summarize.with_streaming_response.create(
            parameters={"asset_id": "mux_asset_123abc"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            summarize = await response.parse()
            assert_matches_type(SummarizeJob, summarize, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        summarize = await async_client.robots.jobs.summarize.retrieve(
            "x",
        )
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.summarize.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        summarize = await response.parse()
        assert_matches_type(SummarizeJob, summarize, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.summarize.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            summarize = await response.parse()
            assert_matches_type(SummarizeJob, summarize, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            await async_client.robots.jobs.summarize.with_raw_response.retrieve(
                "",
            )
