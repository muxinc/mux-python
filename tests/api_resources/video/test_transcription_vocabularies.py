# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mux_python import Mux, AsyncMux
from tests.utils import assert_matches_type
from mux_python.pagination import SyncBasePage, AsyncBasePage
from mux_python.types.video import (
    TranscriptionVocabulary,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTranscriptionVocabularies:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
            name="Mux API Vocabulary",
            passthrough="passthrough",
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mux) -> None:

        response = client.video.transcription_vocabularies.with_raw_response.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = response.parse()
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mux) -> None:
        with client.video.transcription_vocabularies.with_streaming_response.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = response.parse()
            assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.retrieve(
            "TRANSCRIPTION_VOCABULARY_ID",
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mux) -> None:

        response = client.video.transcription_vocabularies.with_raw_response.retrieve(
            "TRANSCRIPTION_VOCABULARY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = response.parse()
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mux) -> None:
        with client.video.transcription_vocabularies.with_streaming_response.retrieve(
            "TRANSCRIPTION_VOCABULARY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = response.parse()
            assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `transcription_vocabulary_id` but received ''"
        ):
            client.video.transcription_vocabularies.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
            name="Mux API Vocabulary - Updated",
            passthrough="passthrough",
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mux) -> None:

        response = client.video.transcription_vocabularies.with_raw_response.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = response.parse()
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mux) -> None:
        with client.video.transcription_vocabularies.with_streaming_response.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = response.parse()
            assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `transcription_vocabulary_id` but received ''"
        ):
            client.video.transcription_vocabularies.with_raw_response.update(
                transcription_vocabulary_id="",
                phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
            )

    @parametrize
    def test_method_list(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.list()
        assert_matches_type(SyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.list(
            limit=10,
            page=0,
        )
        assert_matches_type(SyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mux) -> None:

        response = client.video.transcription_vocabularies.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = response.parse()
        assert_matches_type(SyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mux) -> None:
        with client.video.transcription_vocabularies.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = response.parse()
            assert_matches_type(SyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mux) -> None:
        transcription_vocabulary = client.video.transcription_vocabularies.delete(
            "TRANSCRIPTION_VOCABULARY_ID",
        )
        assert transcription_vocabulary is None

    @parametrize
    def test_raw_response_delete(self, client: Mux) -> None:

        response = client.video.transcription_vocabularies.with_raw_response.delete(
            "TRANSCRIPTION_VOCABULARY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = response.parse()
        assert transcription_vocabulary is None

    @parametrize
    def test_streaming_response_delete(self, client: Mux) -> None:
        with client.video.transcription_vocabularies.with_streaming_response.delete(
            "TRANSCRIPTION_VOCABULARY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = response.parse()
            assert transcription_vocabulary is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `transcription_vocabulary_id` but received ''"
        ):
            client.video.transcription_vocabularies.with_raw_response.delete(
                "",
            )


class TestAsyncTranscriptionVocabularies:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
            name="Mux API Vocabulary",
            passthrough="passthrough",
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMux) -> None:

        response = await async_client.video.transcription_vocabularies.with_raw_response.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = await response.parse()
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMux) -> None:
        async with async_client.video.transcription_vocabularies.with_streaming_response.create(
            phrases=["Mux", "Live Stream", "Playback ID", "video encoding"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = await response.parse()
            assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.retrieve(
            "TRANSCRIPTION_VOCABULARY_ID",
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMux) -> None:

        response = await async_client.video.transcription_vocabularies.with_raw_response.retrieve(
            "TRANSCRIPTION_VOCABULARY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = await response.parse()
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMux) -> None:
        async with async_client.video.transcription_vocabularies.with_streaming_response.retrieve(
            "TRANSCRIPTION_VOCABULARY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = await response.parse()
            assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `transcription_vocabulary_id` but received ''"
        ):
            await async_client.video.transcription_vocabularies.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
            name="Mux API Vocabulary - Updated",
            passthrough="passthrough",
        )
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMux) -> None:

        response = await async_client.video.transcription_vocabularies.with_raw_response.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = await response.parse()
        assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMux) -> None:
        async with async_client.video.transcription_vocabularies.with_streaming_response.update(
            transcription_vocabulary_id="TRANSCRIPTION_VOCABULARY_ID",
            phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = await response.parse()
            assert_matches_type(TranscriptionVocabulary, transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `transcription_vocabulary_id` but received ''"
        ):
            await async_client.video.transcription_vocabularies.with_raw_response.update(
                transcription_vocabulary_id="",
                phrases=["Mux", "Live Stream", "RTMP", "Stream Key"],
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.list()
        assert_matches_type(AsyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.list(
            limit=10,
            page=0,
        )
        assert_matches_type(AsyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMux) -> None:

        response = await async_client.video.transcription_vocabularies.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = await response.parse()
        assert_matches_type(AsyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMux) -> None:
        async with async_client.video.transcription_vocabularies.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = await response.parse()
            assert_matches_type(AsyncBasePage[TranscriptionVocabulary], transcription_vocabulary, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMux) -> None:
        transcription_vocabulary = await async_client.video.transcription_vocabularies.delete(
            "TRANSCRIPTION_VOCABULARY_ID",
        )
        assert transcription_vocabulary is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMux) -> None:

        response = await async_client.video.transcription_vocabularies.with_raw_response.delete(
            "TRANSCRIPTION_VOCABULARY_ID",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        transcription_vocabulary = await response.parse()
        assert transcription_vocabulary is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMux) -> None:
        async with async_client.video.transcription_vocabularies.with_streaming_response.delete(
            "TRANSCRIPTION_VOCABULARY_ID",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            transcription_vocabulary = await response.parse()
            assert transcription_vocabulary is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMux) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `transcription_vocabulary_id` but received ''"
        ):
            await async_client.video.transcription_vocabularies.with_raw_response.delete(
                "",
            )
