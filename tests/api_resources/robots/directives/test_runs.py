# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.robots.directives import DirectiveRun

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestRuns:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        run = client.robots.directives.runs.create(
            directive_id="x",
            asset_id="abc123def456",
        )
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.robots.directives.runs.with_raw_response.create(
            directive_id="x",
            asset_id="abc123def456",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        run = response.parse()
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.robots.directives.runs.with_streaming_response.create(
            directive_id="x",
            asset_id="abc123def456",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            run = response.parse()
            assert_matches_type(DirectiveRun, run, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            client.robots.directives.runs.with_raw_response.create(
                directive_id="",
                asset_id="abc123def456",
            )

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        run = client.robots.directives.runs.retrieve(
            directive_id="x",
            run_id="x",
        )
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.robots.directives.runs.with_raw_response.retrieve(
            directive_id="x",
            run_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        run = response.parse()
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.robots.directives.runs.with_streaming_response.retrieve(
            directive_id="x",
            run_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            run = response.parse()
            assert_matches_type(DirectiveRun, run, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            client.robots.directives.runs.with_raw_response.retrieve(
                directive_id="",
                run_id="x",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            client.robots.directives.runs.with_raw_response.retrieve(
                directive_id="x",
                run_id="",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        run = client.robots.directives.runs.list(
            directive_id="x",
        )
        assert_matches_type(SyncBasePage[DirectiveRun], run, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        run = client.robots.directives.runs.list(
            directive_id="x",
            limit=1,
            page=1,
        )
        assert_matches_type(SyncBasePage[DirectiveRun], run, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.robots.directives.runs.with_raw_response.list(
            directive_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        run = response.parse()
        assert_matches_type(SyncBasePage[DirectiveRun], run, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.robots.directives.runs.with_streaming_response.list(
            directive_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            run = response.parse()
            assert_matches_type(SyncBasePage[DirectiveRun], run, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            client.robots.directives.runs.with_raw_response.list(
                directive_id="",
            )


class TestAsyncRuns:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        run = await async_client.robots.directives.runs.create(
            directive_id="x",
            asset_id="abc123def456",
        )
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.runs.with_raw_response.create(
            directive_id="x",
            asset_id="abc123def456",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        run = await response.parse()
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.runs.with_streaming_response.create(
            directive_id="x",
            asset_id="abc123def456",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            run = await response.parse()
            assert_matches_type(DirectiveRun, run, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            await async_client.robots.directives.runs.with_raw_response.create(
                directive_id="",
                asset_id="abc123def456",
            )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        run = await async_client.robots.directives.runs.retrieve(
            directive_id="x",
            run_id="x",
        )
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.runs.with_raw_response.retrieve(
            directive_id="x",
            run_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        run = await response.parse()
        assert_matches_type(DirectiveRun, run, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.runs.with_streaming_response.retrieve(
            directive_id="x",
            run_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            run = await response.parse()
            assert_matches_type(DirectiveRun, run, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            await async_client.robots.directives.runs.with_raw_response.retrieve(
                directive_id="",
                run_id="x",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `run_id` but received ''"):
            await async_client.robots.directives.runs.with_raw_response.retrieve(
                directive_id="x",
                run_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        run = await async_client.robots.directives.runs.list(
            directive_id="x",
        )
        assert_matches_type(AsyncBasePage[DirectiveRun], run, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        run = await async_client.robots.directives.runs.list(
            directive_id="x",
            limit=1,
            page=1,
        )
        assert_matches_type(AsyncBasePage[DirectiveRun], run, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.directives.runs.with_raw_response.list(
            directive_id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        run = await response.parse()
        assert_matches_type(AsyncBasePage[DirectiveRun], run, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.robots.directives.runs.with_streaming_response.list(
            directive_id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            run = await response.parse()
            assert_matches_type(AsyncBasePage[DirectiveRun], run, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `directive_id` but received ''"):
            await async_client.robots.directives.runs.with_raw_response.list(
                directive_id="",
            )
