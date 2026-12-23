# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.data import Incident, IncidentResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestIncidents:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        incident = client.data.incidents.retrieve(
            "abcd1234",
        )
        assert_matches_type(IncidentResponse, incident, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.data.incidents.with_raw_response.retrieve(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        incident = response.parse()
        assert_matches_type(IncidentResponse, incident, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.data.incidents.with_streaming_response.retrieve(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            incident = response.parse()
            assert_matches_type(IncidentResponse, incident, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `incident_id` but received ''"):
            client.data.incidents.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        incident = client.data.incidents.list()
        assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        incident = client.data.incidents.list(
            limit=0,
            order_by="negative_impact",
            order_direction="asc",
            page=0,
            severity="warning",
            status="open",
        )
        assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.data.incidents.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        incident = response.parse()
        assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.data.incidents.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            incident = response.parse()
            assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_related(self, client: Mux) -> None:
        incident = client.data.incidents.list_related(
            incident_id="abcd1234",
        )
        assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

    @parametrize
    def test_method_list_related_with_all_params(self, client: Mux) -> None:
        incident = client.data.incidents.list_related(
            incident_id="abcd1234",
            limit=0,
            order_by="negative_impact",
            order_direction="asc",
            page=0,
        )
        assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

    @parametrize
    def test_raw_response_list_related(self, client: Mux) -> None:

        response = client.data.incidents.with_raw_response.list_related(
            incident_id="abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        incident = response.parse()
        assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

    @parametrize
    def test_streaming_response_list_related(self, client: Mux) -> None:
        with client.data.incidents.with_streaming_response.list_related(
            incident_id="abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            incident = response.parse()
            assert_matches_type(SyncBasePage[Incident], incident, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list_related(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `incident_id` but received ''"):
            client.data.incidents.with_raw_response.list_related(
                incident_id="",
            )


class TestAsyncIncidents:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        incident = await async_client.data.incidents.retrieve(
            "abcd1234",
        )
        assert_matches_type(IncidentResponse, incident, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.data.incidents.with_raw_response.retrieve(
            "abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        incident = await response.parse()
        assert_matches_type(IncidentResponse, incident, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.data.incidents.with_streaming_response.retrieve(
            "abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            incident = await response.parse()
            assert_matches_type(IncidentResponse, incident, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `incident_id` but received ''"):
            await async_client.data.incidents.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        incident = await async_client.data.incidents.list()
        assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        incident = await async_client.data.incidents.list(
            limit=0,
            order_by="negative_impact",
            order_direction="asc",
            page=0,
            severity="warning",
            status="open",
        )
        assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.data.incidents.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        incident = await response.parse()
        assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.data.incidents.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            incident = await response.parse()
            assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_related(self, async_client: AsyncMux) -> None:
        incident = await async_client.data.incidents.list_related(
            incident_id="abcd1234",
        )
        assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

    @parametrize
    async def test_method_list_related_with_all_params(self, async_client: AsyncMux) -> None:
        incident = await async_client.data.incidents.list_related(
            incident_id="abcd1234",
            limit=0,
            order_by="negative_impact",
            order_direction="asc",
            page=0,
        )
        assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

    @parametrize
    async def test_raw_response_list_related(self, async_client: AsyncMux) -> None:

        response = await async_client.data.incidents.with_raw_response.list_related(
            incident_id="abcd1234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        incident = await response.parse()
        assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

    @parametrize
    async def test_streaming_response_list_related(self, async_client: AsyncMux) -> None:
        async with async_client.data.incidents.with_streaming_response.list_related(
            incident_id="abcd1234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            incident = await response.parse()
            assert_matches_type(AsyncBasePage[Incident], incident, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list_related(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `incident_id` but received ''"):
            await async_client.data.incidents.with_raw_response.list_related(
                incident_id="",
            )
