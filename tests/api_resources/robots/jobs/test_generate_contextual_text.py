# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.types.robots.jobs import (
    GenerateContextualTextJob,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestGenerateContextualText:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        generate_contextual_text = client.robots.jobs.generate_contextual_text.create(
            parameters={
                "artifacts": [{"key": "x_post"}, {"key": "blog_post"}],
                "asset_id": "mux_asset_123abc",
                "variants": [{"key": "product_led"}, {"key": "insight_led"}],
            },
        )
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        generate_contextual_text = client.robots.jobs.generate_contextual_text.create(
            parameters={
                "artifacts": [
                    {
                        "key": "x_post",
                        "channel": "x",
                        "format": "plain",
                        "instructions": "x",
                        "max_length": {
                            "unit": "characters",
                            "value": 280,
                        },
                    },
                    {
                        "key": "blog_post",
                        "channel": "generic",
                        "format": "markdown",
                        "instructions": "x",
                        "max_length": {
                            "unit": "words",
                            "value": 1200,
                        },
                    },
                ],
                "asset_id": "mux_asset_123abc",
                "variants": [
                    {
                        "key": "product_led",
                        "instructions": "Use a promotional, product-led angle.",
                    },
                    {
                        "key": "insight_led",
                        "instructions": "Use an educational, insight-led angle.",
                    },
                ],
                "language_code": "olg-hCYD-0BWppl",
                "output_language_code": "olg-hCYD-0BWppl",
                "output_steering": {
                    "audience": "Video developers",
                    "brand_terms": ["x"],
                    "call_to_action": "none",
                    "scope": {
                        "end_time": 1,
                        "start_time": 0,
                    },
                    "voice": "conversational",
                },
                "use_shots": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.robots.jobs.generate_contextual_text.with_raw_response.create(
            parameters={
                "artifacts": [{"key": "x_post"}, {"key": "blog_post"}],
                "asset_id": "mux_asset_123abc",
                "variants": [{"key": "product_led"}, {"key": "insight_led"}],
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        generate_contextual_text = response.parse()
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.robots.jobs.generate_contextual_text.with_streaming_response.create(
            parameters={
                "artifacts": [{"key": "x_post"}, {"key": "blog_post"}],
                "asset_id": "mux_asset_123abc",
                "variants": [{"key": "product_led"}, {"key": "insight_led"}],
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            generate_contextual_text = response.parse()
            assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        generate_contextual_text = client.robots.jobs.generate_contextual_text.retrieve(
            "x",
        )
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.robots.jobs.generate_contextual_text.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        generate_contextual_text = response.parse()
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.robots.jobs.generate_contextual_text.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            generate_contextual_text = response.parse()
            assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            client.robots.jobs.generate_contextual_text.with_raw_response.retrieve(
                "",
            )


class TestAsyncGenerateContextualText:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        generate_contextual_text = await async_client.robots.jobs.generate_contextual_text.create(
            parameters={
                "artifacts": [{"key": "x_post"}, {"key": "blog_post"}],
                "asset_id": "mux_asset_123abc",
                "variants": [{"key": "product_led"}, {"key": "insight_led"}],
            },
        )
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        generate_contextual_text = await async_client.robots.jobs.generate_contextual_text.create(
            parameters={
                "artifacts": [
                    {
                        "key": "x_post",
                        "channel": "x",
                        "format": "plain",
                        "instructions": "x",
                        "max_length": {
                            "unit": "characters",
                            "value": 280,
                        },
                    },
                    {
                        "key": "blog_post",
                        "channel": "generic",
                        "format": "markdown",
                        "instructions": "x",
                        "max_length": {
                            "unit": "words",
                            "value": 1200,
                        },
                    },
                ],
                "asset_id": "mux_asset_123abc",
                "variants": [
                    {
                        "key": "product_led",
                        "instructions": "Use a promotional, product-led angle.",
                    },
                    {
                        "key": "insight_led",
                        "instructions": "Use an educational, insight-led angle.",
                    },
                ],
                "language_code": "olg-hCYD-0BWppl",
                "output_language_code": "olg-hCYD-0BWppl",
                "output_steering": {
                    "audience": "Video developers",
                    "brand_terms": ["x"],
                    "call_to_action": "none",
                    "scope": {
                        "end_time": 1,
                        "start_time": 0,
                    },
                    "voice": "conversational",
                },
                "use_shots": True,
            },
            passthrough="passthrough",
        )
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.generate_contextual_text.with_raw_response.create(
            parameters={
                "artifacts": [{"key": "x_post"}, {"key": "blog_post"}],
                "asset_id": "mux_asset_123abc",
                "variants": [{"key": "product_led"}, {"key": "insight_led"}],
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        generate_contextual_text = await response.parse()
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.generate_contextual_text.with_streaming_response.create(
            parameters={
                "artifacts": [{"key": "x_post"}, {"key": "blog_post"}],
                "asset_id": "mux_asset_123abc",
                "variants": [{"key": "product_led"}, {"key": "insight_led"}],
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            generate_contextual_text = await response.parse()
            assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        generate_contextual_text = await async_client.robots.jobs.generate_contextual_text.retrieve(
            "x",
        )
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.generate_contextual_text.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        generate_contextual_text = await response.parse()
        assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.generate_contextual_text.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            generate_contextual_text = await response.parse()
            assert_matches_type(GenerateContextualTextJob, generate_contextual_text, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            await async_client.robots.jobs.generate_contextual_text.with_raw_response.retrieve(
                "",
            )
