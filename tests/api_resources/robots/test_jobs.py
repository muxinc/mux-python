# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.robots import JobSummary

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestJobs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        job = client.robots.jobs.list()
        assert_matches_type(SyncBasePage[JobSummary], job, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        job = client.robots.jobs.list(
            asset_id="x",
            limit=1,
            page=1,
            status="pending",
            workflow="analyze-structure",
        )
        assert_matches_type(SyncBasePage[JobSummary], job, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.robots.jobs.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        job = response.parse()
        assert_matches_type(SyncBasePage[JobSummary], job, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.robots.jobs.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            job = response.parse()
            assert_matches_type(SyncBasePage[JobSummary], job, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_cancel(self, client: Mux) -> None:
        job = client.robots.jobs.cancel(
            "x",
        )
        assert_matches_type(JobSummary, job, path=["response"])

    @parametrize
    def test_raw_response_cancel(self, client: Mux) -> None:

        response = client.robots.jobs.with_raw_response.cancel(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        job = response.parse()
        assert_matches_type(JobSummary, job, path=["response"])

    @parametrize
    def test_streaming_response_cancel(self, client: Mux) -> None:
        with client.robots.jobs.with_streaming_response.cancel(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            job = response.parse()
            assert_matches_type(JobSummary, job, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_cancel(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            client.robots.jobs.with_raw_response.cancel(
                "",
            )


class TestAsyncJobs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        job = await async_client.robots.jobs.list()
        assert_matches_type(AsyncBasePage[JobSummary], job, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        job = await async_client.robots.jobs.list(
            asset_id="x",
            limit=1,
            page=1,
            status="pending",
            workflow="analyze-structure",
        )
        assert_matches_type(AsyncBasePage[JobSummary], job, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        job = await response.parse()
        assert_matches_type(AsyncBasePage[JobSummary], job, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            job = await response.parse()
            assert_matches_type(AsyncBasePage[JobSummary], job, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_cancel(self, async_client: AsyncMux) -> None:
        job = await async_client.robots.jobs.cancel(
            "x",
        )
        assert_matches_type(JobSummary, job, path=["response"])

    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncMux) -> None:

        response = await async_client.robots.jobs.with_raw_response.cancel(
            "x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        job = await response.parse()
        assert_matches_type(JobSummary, job, path=["response"])

    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncMux) -> None:
        async with async_client.robots.jobs.with_streaming_response.cancel(
            "x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            job = await response.parse()
            assert_matches_type(JobSummary, job, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `job_id` but received ''"):
            await async_client.robots.jobs.with_raw_response.cancel(
                "",
            )
