# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.data import Annotation

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAnnotations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        annotation = client.data.annotations.create(
            date=1745438400,
            note="This is a note",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        annotation = client.data.annotations.create(
            date=1745438400,
            note="This is a note",
            sub_property_id="123456",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.data.annotations.with_raw_response.create(
            date=1745438400,
            note="This is a note",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = response.parse()
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.data.annotations.with_streaming_response.create(
            date=1745438400,
            note="This is a note",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = response.parse()
            assert_matches_type(Annotation, annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        annotation = client.data.annotations.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.data.annotations.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = response.parse()
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.data.annotations.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = response.parse()
            assert_matches_type(Annotation, annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `annotation_id` but received ''"):
            client.data.annotations.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mux) -> None:
        annotation = client.data.annotations.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mux) -> None:
        annotation = client.data.annotations.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
            sub_property_id="123456",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mux) -> None:

        response = client.data.annotations.with_raw_response.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = response.parse()
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mux) -> None:
        with client.data.annotations.with_streaming_response.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = response.parse()
            assert_matches_type(Annotation, annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `annotation_id` but received ''"):
            client.data.annotations.with_raw_response.update(
                annotation_id="",
                date=1745438400,
                note="This is a note",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        annotation = client.data.annotations.list()
        assert_matches_type(SyncBasePage[Annotation], annotation, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        annotation = client.data.annotations.list(
            limit=0,
            order_direction="asc",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(SyncBasePage[Annotation], annotation, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.data.annotations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = response.parse()
        assert_matches_type(SyncBasePage[Annotation], annotation, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.data.annotations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = response.parse()
            assert_matches_type(SyncBasePage[Annotation], annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        annotation = client.data.annotations.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert annotation is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.data.annotations.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = response.parse()
        assert annotation is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.data.annotations.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = response.parse()
            assert annotation is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `annotation_id` but received ''"):
            client.data.annotations.with_raw_response.delete(
                "",
            )


class TestAsyncAnnotations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.create(
            date=1745438400,
            note="This is a note",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.create(
            date=1745438400,
            note="This is a note",
            sub_property_id="123456",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.data.annotations.with_raw_response.create(
            date=1745438400,
            note="This is a note",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = await response.parse()
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.data.annotations.with_streaming_response.create(
            date=1745438400,
            note="This is a note",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = await response.parse()
            assert_matches_type(Annotation, annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.data.annotations.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = await response.parse()
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.data.annotations.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = await response.parse()
            assert_matches_type(Annotation, annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `annotation_id` but received ''"):
            await async_client.data.annotations.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
            sub_property_id="123456",
        )
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMux) -> None:

        response = await async_client.data.annotations.with_raw_response.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = await response.parse()
        assert_matches_type(Annotation, annotation, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMux) -> None:
        async with async_client.data.annotations.with_streaming_response.update(
            annotation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            date=1745438400,
            note="This is a note",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = await response.parse()
            assert_matches_type(Annotation, annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `annotation_id` but received ''"):
            await async_client.data.annotations.with_raw_response.update(
                annotation_id="",
                date=1745438400,
                note="This is a note",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.list()
        assert_matches_type(AsyncBasePage[Annotation], annotation, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.list(
            limit=0,
            order_direction="asc",
            page=0,
            timeframe=["string"],
        )
        assert_matches_type(AsyncBasePage[Annotation], annotation, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.data.annotations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = await response.parse()
        assert_matches_type(AsyncBasePage[Annotation], annotation, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.data.annotations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = await response.parse()
            assert_matches_type(AsyncBasePage[Annotation], annotation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        annotation = await async_client.data.annotations.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert annotation is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.data.annotations.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        annotation = await response.parse()
        assert annotation is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.data.annotations.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            annotation = await response.parse()
            assert annotation is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `annotation_id` but received ''"):
            await async_client.data.annotations.with_raw_response.delete(
                "",
            )
