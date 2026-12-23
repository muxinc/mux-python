# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.robots.jobs import (
    TranslateCaptionsJob,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTranslateCaptions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        translate_caption = client.robots.jobs.translate_captions.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
            },
        )
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        translate_caption = client.robots.jobs.translate_captions.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
                "never_translate": ["Mux"],
                "replace_existing_tracks": "fail",
                "track_name": "x",
                "upload_to_mux": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.robots.jobs.translate_captions.with_raw_response.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translate_caption = response.parse()
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.robots.jobs.translate_captions.with_streaming_response.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translate_caption = response.parse()
            assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        translate_caption = client.robots.jobs.translate_captions.retrieve(
            "x",
        )
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.robots.jobs.translate_captions.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translate_caption = response.parse()
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.robots.jobs.translate_captions.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translate_caption = response.parse()
            assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            client.robots.jobs.translate_captions.with_raw_response.retrieve(
                "",
            )


class TestAsyncTranslateCaptions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        translate_caption = await async_client.robots.jobs.translate_captions.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
            },
        )
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        translate_caption = await async_client.robots.jobs.translate_captions.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
                "never_translate": ["Mux"],
                "replace_existing_tracks": "fail",
                "track_name": "x",
                "upload_to_mux": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.translate_captions.with_raw_response.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translate_caption = await response.parse()
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.translate_captions.with_streaming_response.create(
            parameters={
                "asset_id": "mux_asset_123abc",
                "output_language_code": "es",
                "track_id": "enabc123def456",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translate_caption = await response.parse()
            assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        translate_caption = await async_client.robots.jobs.translate_captions.retrieve(
            "x",
        )
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.translate_captions.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translate_caption = await response.parse()
        assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.translate_captions.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translate_caption = await response.parse()
            assert_matches_type(TranslateCaptionsJob, translate_caption, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            await async_client.robots.jobs.translate_captions.with_raw_response.retrieve(
                "",
            )
