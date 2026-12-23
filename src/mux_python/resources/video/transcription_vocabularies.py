# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._wrappers import DataWrapper
from ...pagination import SyncBasePage, AsyncBasePage
from ...types.video import (
    transcription_vocabulary_list_params,
    transcription_vocabulary_create_params,
    transcription_vocabulary_update_params,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.video.transcription_vocabulary import TranscriptionVocabulary

__all__ = ["TranscriptionVocabulariesResource", "AsyncTranscriptionVocabulariesResource"]


class TranscriptionVocabulariesResource(SyncAPIResource):
    """
    Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
    """

    @cached_property
    def with_raw_response(self) -> TranscriptionVocabulariesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return TranscriptionVocabulariesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TranscriptionVocabulariesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return TranscriptionVocabulariesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        phrases: SequenceNotStr[str],
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranscriptionVocabulary:
        """
        Create a new Transcription Vocabulary.

        Args:
          phrases: Phrases, individual words, or proper names to include in the Transcription
              Vocabulary. When the Transcription Vocabulary is attached to a live stream's
              `generated_subtitles`, the probability of successful speech recognition for
              these words or phrases is boosted.

          name: The user-supplied name of the Transcription Vocabulary.

          passthrough: Arbitrary user-supplied metadata set for the Transcription Vocabulary. Max 255
              characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/video/v1/transcription-vocabularies"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/transcription-vocabularies",
            body=maybe_transform(
                {
                    "phrases": phrases,
                    "name": name,
                    "passthrough": passthrough,
                },
                transcription_vocabulary_create_params.TranscriptionVocabularyCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[TranscriptionVocabulary]._unwrapper,
            ),
            cast_to=cast(Type[TranscriptionVocabulary], DataWrapper[TranscriptionVocabulary]),
        )

    def retrieve(
        self,
        transcription_vocabulary_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranscriptionVocabulary:
        """
        Retrieves the details of a Transcription Vocabulary that has previously been
        created. Supply the unique Transcription Vocabulary ID and Mux will return the
        corresponding Transcription Vocabulary information. The same information is
        returned when creating a Transcription Vocabulary.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not transcription_vocabulary_id:
            raise ValueError(
                f"Expected a non-empty value for `transcription_vocabulary_id` but received {transcription_vocabulary_id!r}"
            )
        return self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/transcription-vocabularies/{transcription_vocabulary_id}",
                transcription_vocabulary_id=transcription_vocabulary_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[TranscriptionVocabulary]._unwrapper,
            ),
            cast_to=cast(Type[TranscriptionVocabulary], DataWrapper[TranscriptionVocabulary]),
        )

    def update(
        self,
        transcription_vocabulary_id: str,
        *,
        phrases: SequenceNotStr[str],
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranscriptionVocabulary:
        """Updates the details of a previously-created Transcription Vocabulary.

        Updates to
        Transcription Vocabularies are allowed while associated live streams are active.
        However, updates will not be applied to those streams while they are active.

        Args:
          phrases: Phrases, individual words, or proper names to include in the Transcription
              Vocabulary. When the Transcription Vocabulary is attached to a live stream's
              `generated_subtitles`, the probability of successful speech recognition for
              these words or phrases is boosted.

          name: The user-supplied name of the Transcription Vocabulary.

          passthrough: Arbitrary user-supplied metadata set for the Transcription Vocabulary. Max 255
              characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not transcription_vocabulary_id:
            raise ValueError(
                f"Expected a non-empty value for `transcription_vocabulary_id` but received {transcription_vocabulary_id!r}"
            )
        return self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/transcription-vocabularies/{transcription_vocabulary_id}",
                transcription_vocabulary_id=transcription_vocabulary_id,
            ),
            body=maybe_transform(
                {
                    "phrases": phrases,
                    "name": name,
                    "passthrough": passthrough,
                },
                transcription_vocabulary_update_params.TranscriptionVocabularyUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[TranscriptionVocabulary]._unwrapper,
            ),
            cast_to=cast(Type[TranscriptionVocabulary], DataWrapper[TranscriptionVocabulary]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[TranscriptionVocabulary]:
        """
        List all Transcription Vocabularies.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/transcription-vocabularies"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/transcription-vocabularies",
            page=SyncBasePage[TranscriptionVocabulary],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "page": page,
                    },
                    transcription_vocabulary_list_params.TranscriptionVocabularyListParams,
                ),
            ),
            model=TranscriptionVocabulary,
        )

    def delete(
        self,
        transcription_vocabulary_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a Transcription Vocabulary.

        The Transcription Vocabulary's ID will be
        disassociated from any live streams using it. Transcription Vocabularies can be
        deleted while associated live streams are active. However, the words and phrases
        in the deleted Transcription Vocabulary will remain attached to those streams
        while they are active.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not transcription_vocabulary_id:
            raise ValueError(
                f"Expected a non-empty value for `transcription_vocabulary_id` but received {transcription_vocabulary_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/transcription-vocabularies/{transcription_vocabulary_id}",
                transcription_vocabulary_id=transcription_vocabulary_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncTranscriptionVocabulariesResource(AsyncAPIResource):
    """
    Transcription Vocabularies allows you to provide collections of phrases like proper nouns, technical jargon, and uncommon words as part of captioning workflows. When using Auto-Generated Captions, Transcription Vocabularies increase the likelihood of correct speech recognition for these words and phrases.
    """

    @cached_property
    def with_raw_response(self) -> AsyncTranscriptionVocabulariesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTranscriptionVocabulariesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTranscriptionVocabulariesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncTranscriptionVocabulariesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        phrases: SequenceNotStr[str],
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranscriptionVocabulary:
        """
        Create a new Transcription Vocabulary.

        Args:
          phrases: Phrases, individual words, or proper names to include in the Transcription
              Vocabulary. When the Transcription Vocabulary is attached to a live stream's
              `generated_subtitles`, the probability of successful speech recognition for
              these words or phrases is boosted.

          name: The user-supplied name of the Transcription Vocabulary.

          passthrough: Arbitrary user-supplied metadata set for the Transcription Vocabulary. Max 255
              characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/video/v1/transcription-vocabularies"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/transcription-vocabularies",
            body=await async_maybe_transform(
                {
                    "phrases": phrases,
                    "name": name,
                    "passthrough": passthrough,
                },
                transcription_vocabulary_create_params.TranscriptionVocabularyCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[TranscriptionVocabulary]._unwrapper,
            ),
            cast_to=cast(Type[TranscriptionVocabulary], DataWrapper[TranscriptionVocabulary]),
        )

    async def retrieve(
        self,
        transcription_vocabulary_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranscriptionVocabulary:
        """
        Retrieves the details of a Transcription Vocabulary that has previously been
        created. Supply the unique Transcription Vocabulary ID and Mux will return the
        corresponding Transcription Vocabulary information. The same information is
        returned when creating a Transcription Vocabulary.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not transcription_vocabulary_id:
            raise ValueError(
                f"Expected a non-empty value for `transcription_vocabulary_id` but received {transcription_vocabulary_id!r}"
            )
        return await self._get(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/transcription-vocabularies/{transcription_vocabulary_id}",
                transcription_vocabulary_id=transcription_vocabulary_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[TranscriptionVocabulary]._unwrapper,
            ),
            cast_to=cast(Type[TranscriptionVocabulary], DataWrapper[TranscriptionVocabulary]),
        )

    async def update(
        self,
        transcription_vocabulary_id: str,
        *,
        phrases: SequenceNotStr[str],
        name: str | Omit = omit,
        passthrough: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranscriptionVocabulary:
        """Updates the details of a previously-created Transcription Vocabulary.

        Updates to
        Transcription Vocabularies are allowed while associated live streams are active.
        However, updates will not be applied to those streams while they are active.

        Args:
          phrases: Phrases, individual words, or proper names to include in the Transcription
              Vocabulary. When the Transcription Vocabulary is attached to a live stream's
              `generated_subtitles`, the probability of successful speech recognition for
              these words or phrases is boosted.

          name: The user-supplied name of the Transcription Vocabulary.

          passthrough: Arbitrary user-supplied metadata set for the Transcription Vocabulary. Max 255
              characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not transcription_vocabulary_id:
            raise ValueError(
                f"Expected a non-empty value for `transcription_vocabulary_id` but received {transcription_vocabulary_id!r}"
            )
        return await self._put(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/transcription-vocabularies/{transcription_vocabulary_id}",
                transcription_vocabulary_id=transcription_vocabulary_id,
            ),
            body=await async_maybe_transform(
                {
                    "phrases": phrases,
                    "name": name,
                    "passthrough": passthrough,
                },
                transcription_vocabulary_update_params.TranscriptionVocabularyUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[TranscriptionVocabulary]._unwrapper,
            ),
            cast_to=cast(Type[TranscriptionVocabulary], DataWrapper[TranscriptionVocabulary]),
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[TranscriptionVocabulary, AsyncBasePage[TranscriptionVocabulary]]:
        """
        List all Transcription Vocabularies.

        Args:
          limit: Number of items to include in the response

          page: Offset by this many pages, of the size of `limit`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/video/v1/transcription-vocabularies"
            if self._client._base_url_overridden
            else "https://api.mux.com/video/v1/transcription-vocabularies",
            page=AsyncBasePage[TranscriptionVocabulary],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "page": page,
                    },
                    transcription_vocabulary_list_params.TranscriptionVocabularyListParams,
                ),
            ),
            model=TranscriptionVocabulary,
        )

    async def delete(
        self,
        transcription_vocabulary_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a Transcription Vocabulary.

        The Transcription Vocabulary's ID will be
        disassociated from any live streams using it. Transcription Vocabularies can be
        deleted while associated live streams are active. However, the words and phrases
        in the deleted Transcription Vocabulary will remain attached to those streams
        while they are active.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not transcription_vocabulary_id:
            raise ValueError(
                f"Expected a non-empty value for `transcription_vocabulary_id` but received {transcription_vocabulary_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template(
                "/video/v1/transcription-vocabularies/{transcription_vocabulary_id}",
                transcription_vocabulary_id=transcription_vocabulary_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class TranscriptionVocabulariesResourceWithRawResponse:
    def __init__(self, transcription_vocabularies: TranscriptionVocabulariesResource) -> None:
        self._transcription_vocabularies = transcription_vocabularies

        self.create = to_raw_response_wrapper(
            transcription_vocabularies.create,
        )
        self.retrieve = to_raw_response_wrapper(
            transcription_vocabularies.retrieve,
        )
        self.update = to_raw_response_wrapper(
            transcription_vocabularies.update,
        )
        self.list = to_raw_response_wrapper(
            transcription_vocabularies.list,
        )
        self.delete = to_raw_response_wrapper(
            transcription_vocabularies.delete,
        )


class AsyncTranscriptionVocabulariesResourceWithRawResponse:
    def __init__(self, transcription_vocabularies: AsyncTranscriptionVocabulariesResource) -> None:
        self._transcription_vocabularies = transcription_vocabularies

        self.create = async_to_raw_response_wrapper(
            transcription_vocabularies.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            transcription_vocabularies.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            transcription_vocabularies.update,
        )
        self.list = async_to_raw_response_wrapper(
            transcription_vocabularies.list,
        )
        self.delete = async_to_raw_response_wrapper(
            transcription_vocabularies.delete,
        )


class TranscriptionVocabulariesResourceWithStreamingResponse:
    def __init__(self, transcription_vocabularies: TranscriptionVocabulariesResource) -> None:
        self._transcription_vocabularies = transcription_vocabularies

        self.create = to_streamed_response_wrapper(
            transcription_vocabularies.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            transcription_vocabularies.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            transcription_vocabularies.update,
        )
        self.list = to_streamed_response_wrapper(
            transcription_vocabularies.list,
        )
        self.delete = to_streamed_response_wrapper(
            transcription_vocabularies.delete,
        )


class AsyncTranscriptionVocabulariesResourceWithStreamingResponse:
    def __init__(self, transcription_vocabularies: AsyncTranscriptionVocabulariesResource) -> None:
        self._transcription_vocabularies = transcription_vocabularies

        self.create = async_to_streamed_response_wrapper(
            transcription_vocabularies.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            transcription_vocabularies.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            transcription_vocabularies.update,
        )
        self.list = async_to_streamed_response_wrapper(
            transcription_vocabularies.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            transcription_vocabularies.delete,
        )
