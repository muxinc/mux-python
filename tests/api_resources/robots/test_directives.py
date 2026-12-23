# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.robots import (
    Directive,
    DirectiveListResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDirectives:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        directive = client.robots.directives.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        directive = client.robots.directives.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                    "inputs": ["x"],
                    "parameters": {
                        "include_transcript": True,
                        "language_code": "x",
                        "max_samples": 1,
                        "on_flagged": {"action": "delete_playback_ids"},
                        "output_steering": {
                            "scope": {
                                "end_time": 1,
                                "start_time": 0,
                            }
                        },
                        "sampling_interval": 5,
                        "thresholds": {
                            "sexual": 0,
                            "violence": 0,
                        },
                    },
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
            automation={
                "conditions": {
                    "field": "duration",
                    "operator": "greater_than_or_equal",
                    "value": 600,
                },
                "enabled": True,
            },
            resources=[
                {
                    "kind": "subtitles",
                    "reference_id": "subtitles_en",
                    "type": "video.asset.track",
                    "language_code": "en",
                    "source": {"via": "external"},
                }
            ],
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.robots.directives.with_raw_response.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = response.parse()
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.robots.directives.with_streaming_response.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = response.parse()
            assert_matches_type(Directive, directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        directive = client.robots.directives.retrieve(
            "x",
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.robots.directives.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = response.parse()
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.robots.directives.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = response.parse()
            assert_matches_type(Directive, directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            client.robots.directives.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mux) -> None:
        directive = client.robots.directives.update(
            directive_id="x",
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mux) -> None:
        directive = client.robots.directives.update(
            directive_id="x",
            automation={
                "conditions": {
                    "field": "duration",
                    "operator": "greater_than_or_equal",
                    "value": 600,
                },
                "enabled": True,
            },
            name="Tutorial processing",
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mux) -> None:

        response = client.robots.directives.with_raw_response.update(
            directive_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = response.parse()
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mux) -> None:
        with client.robots.directives.with_streaming_response.update(
            directive_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = response.parse()
            assert_matches_type(Directive, directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            client.robots.directives.with_raw_response.update(
                directive_id="",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        directive = client.robots.directives.list()
        assert_matches_type(SyncBasePage[DirectiveListResponse], directive, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        directive = client.robots.directives.list(
            limit=1,
            page=1,
        )
        assert_matches_type(SyncBasePage[DirectiveListResponse], directive, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.robots.directives.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = response.parse()
        assert_matches_type(SyncBasePage[DirectiveListResponse], directive, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.robots.directives.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = response.parse()
            assert_matches_type(SyncBasePage[DirectiveListResponse], directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        directive = client.robots.directives.delete(
            "x",
        )
        assert directive is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.robots.directives.with_raw_response.delete(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = response.parse()
        assert directive is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.robots.directives.with_streaming_response.delete(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = response.parse()
            assert directive is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            client.robots.directives.with_raw_response.delete(
                "",
            )


class TestAsyncDirectives:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                    "inputs": ["x"],
                    "parameters": {
                        "include_transcript": True,
                        "language_code": "x",
                        "max_samples": 1,
                        "on_flagged": {"action": "delete_playback_ids"},
                        "output_steering": {
                            "scope": {
                                "end_time": 1,
                                "start_time": 0,
                            }
                        },
                        "sampling_interval": 5,
                        "thresholds": {
                            "sexual": 0,
                            "violence": 0,
                        },
                    },
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
            automation={
                "conditions": {
                    "field": "duration",
                    "operator": "greater_than_or_equal",
                    "value": 600,
                },
                "enabled": True,
            },
            resources=[
                {
                    "kind": "subtitles",
                    "reference_id": "subtitles_en",
                    "type": "video.asset.track",
                    "language_code": "en",
                    "source": {"via": "external"},
                }
            ],
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.with_raw_response.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = await response.parse()
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.with_streaming_response.create(
            bindings=[
                {
                    "reference_id": "moderation",
                    "workflow": "moderate",
                }
            ],
            name="Moderate new assets",
            subject={"type": "video.asset"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = await response.parse()
            assert_matches_type(Directive, directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.retrieve(
            "x",
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.with_raw_response.retrieve(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = await response.parse()
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.with_streaming_response.retrieve(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = await response.parse()
            assert_matches_type(Directive, directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            await async_client.robots.directives.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.update(
            directive_id="x",
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.update(
            directive_id="x",
            automation={
                "conditions": {
                    "field": "duration",
                    "operator": "greater_than_or_equal",
                    "value": 600,
                },
                "enabled": True,
            },
            name="Tutorial processing",
        )
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.with_raw_response.update(
            directive_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = await response.parse()
        assert_matches_type(Directive, directive, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.with_streaming_response.update(
            directive_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = await response.parse()
            assert_matches_type(Directive, directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            await async_client.robots.directives.with_raw_response.update(
                directive_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.list()
        assert_matches_type(AsyncBasePage[DirectiveListResponse], directive, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.list(
            limit=1,
            page=1,
        )
        assert_matches_type(AsyncBasePage[DirectiveListResponse], directive, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = await response.parse()
        assert_matches_type(AsyncBasePage[DirectiveListResponse], directive, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = await response.parse()
            assert_matches_type(AsyncBasePage[DirectiveListResponse], directive, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        directive = await async_client.robots.directives.delete(
            "x",
        )
        assert directive is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.with_raw_response.delete(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        directive = await response.parse()
        assert directive is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.with_streaming_response.delete(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            directive = await response.parse()
            assert directive is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            await async_client.robots.directives.with_raw_response.delete(
                "",
            )
