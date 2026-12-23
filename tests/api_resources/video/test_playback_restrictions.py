# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.video import (
    PlaybackRestriction,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPlaybackRestrictions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.create(
            referrer={"allowed_domains": ["*.example.com"]},
            user_agent={},
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.create(
            referrer={
                "allowed_domains": ["*.example.com"],
                "allow_no_referrer": True,
            },
            user_agent={
                "allow_high_risk_user_agent": False,
                "allow_no_user_agent": False,
            },
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.video.playback_restrictions.with_raw_response.create(
            referrer={"allowed_domains": ["*.example.com"]},
            user_agent={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.video.playback_restrictions.with_streaming_response.create(
            referrer={"allowed_domains": ["*.example.com"]},
            user_agent={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.retrieve(
            "PLAYBACK_RESTRICTION_ID",
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.video.playback_restrictions.with_raw_response.retrieve(
            "PLAYBACK_RESTRICTION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.video.playback_restrictions.with_streaming_response.retrieve(
            "PLAYBACK_RESTRICTION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            client.video.playback_restrictions.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.list()
        assert_matches_type(SyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.list(
            limit=0,
            page=0,
        )
        assert_matches_type(SyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.playback_restrictions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = response.parse()
        assert_matches_type(SyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.playback_restrictions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = response.parse()
            assert_matches_type(SyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.delete(
            "PLAYBACK_RESTRICTION_ID",
        )
        assert playback_restriction is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.video.playback_restrictions.with_raw_response.delete(
            "PLAYBACK_RESTRICTION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = response.parse()
        assert playback_restriction is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.video.playback_restrictions.with_streaming_response.delete(
            "PLAYBACK_RESTRICTION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = response.parse()
            assert playback_restriction is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            client.video.playback_restrictions.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_update_referrer(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_method_update_referrer_with_all_params(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
            allow_no_referrer=True,
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_raw_response_update_referrer(self, client: Mux) -> None:

        response = client.video.playback_restrictions.with_raw_response.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_streaming_response_update_referrer(self, client: Mux) -> None:
        with client.video.playback_restrictions.with_streaming_response.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_referrer(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            client.video.playback_restrictions.with_raw_response.update_referrer(
                playback_restriction_id="",
                allowed_domains=["*.example.com"],
            )

    @parametrize
    def test_method_update_user_agent(self, client: Mux) -> None:
        playback_restriction = client.video.playback_restrictions.update_user_agent(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allow_high_risk_user_agent=False,
            allow_no_user_agent=False,
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_raw_response_update_user_agent(self, client: Mux) -> None:

        response = client.video.playback_restrictions.with_raw_response.update_user_agent(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allow_high_risk_user_agent=False,
            allow_no_user_agent=False,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    def test_streaming_response_update_user_agent(self, client: Mux) -> None:
        with client.video.playback_restrictions.with_streaming_response.update_user_agent(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allow_high_risk_user_agent=False,
            allow_no_user_agent=False,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_user_agent(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            client.video.playback_restrictions.with_raw_response.update_user_agent(
                playback_restriction_id="",
                allow_high_risk_user_agent=False,
                allow_no_user_agent=False,
            )


class TestAsyncPlaybackRestrictions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.create(
            referrer={"allowed_domains": ["*.example.com"]},
            user_agent={},
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.create(
            referrer={
                "allowed_domains": ["*.example.com"],
                "allow_no_referrer": True,
            },
            user_agent={
                "allow_high_risk_user_agent": False,
                "allow_no_user_agent": False,
            },
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback_restrictions.with_raw_response.create(
            referrer={"allowed_domains": ["*.example.com"]},
            user_agent={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = await response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback_restrictions.with_streaming_response.create(
            referrer={"allowed_domains": ["*.example.com"]},
            user_agent={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = await response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.retrieve(
            "PLAYBACK_RESTRICTION_ID",
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback_restrictions.with_raw_response.retrieve(
            "PLAYBACK_RESTRICTION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = await response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback_restrictions.with_streaming_response.retrieve(
            "PLAYBACK_RESTRICTION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = await response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            await async_client.video.playback_restrictions.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.list()
        assert_matches_type(AsyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.list(
            limit=0,
            page=0,
        )
        assert_matches_type(AsyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback_restrictions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = await response.parse()
        assert_matches_type(AsyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback_restrictions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = await response.parse()
            assert_matches_type(AsyncBasePage[PlaybackRestriction], playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.delete(
            "PLAYBACK_RESTRICTION_ID",
        )
        assert playback_restriction is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback_restrictions.with_raw_response.delete(
            "PLAYBACK_RESTRICTION_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = await response.parse()
        assert playback_restriction is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback_restrictions.with_streaming_response.delete(
            "PLAYBACK_RESTRICTION_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = await response.parse()
            assert playback_restriction is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            await async_client.video.playback_restrictions.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_update_referrer(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_method_update_referrer_with_all_params(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
            allow_no_referrer=True,
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_raw_response_update_referrer(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback_restrictions.with_raw_response.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = await response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_streaming_response_update_referrer(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback_restrictions.with_streaming_response.update_referrer(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allowed_domains=["*.example.com"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = await response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_referrer(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            await async_client.video.playback_restrictions.with_raw_response.update_referrer(
                playback_restriction_id="",
                allowed_domains=["*.example.com"],
            )

    @parametrize
    async def test_method_update_user_agent(self, async_client: AsyncMux) -> None:
        playback_restriction = await async_client.video.playback_restrictions.update_user_agent(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allow_high_risk_user_agent=False,
            allow_no_user_agent=False,
        )
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_raw_response_update_user_agent(self, async_client: AsyncMux) -> None:

        response = await async_client.video.playback_restrictions.with_raw_response.update_user_agent(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allow_high_risk_user_agent=False,
            allow_no_user_agent=False,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        playback_restriction = await response.parse()
        assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

    @parametrize
    async def test_streaming_response_update_user_agent(self, async_client: AsyncMux) -> None:
        async with async_client.video.playback_restrictions.with_streaming_response.update_user_agent(
            playback_restriction_id="PLAYBACK_RESTRICTION_ID",
            allow_high_risk_user_agent=False,
            allow_no_user_agent=False,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            playback_restriction = await response.parse()
            assert_matches_type(PlaybackRestriction, playback_restriction, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_user_agent(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `playback_restriction_id` but received ''"
        ):
            await async_client.video.playback_restrictions.with_raw_response.update_user_agent(
                playback_restriction_id="",
                allow_high_risk_user_agent=False,
                allow_no_user_agent=False,
            )
