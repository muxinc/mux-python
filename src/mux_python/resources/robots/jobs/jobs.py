# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast
from typing_extensions import Literal

import httpx

from .moderate import (
    ModerateResource,
    AsyncModerateResource,
    ModerateResourceWithRawResponse,
    AsyncModerateResourceWithRawResponse,
    ModerateResourceWithStreamingResponse,
    AsyncModerateResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform
from .summarize import (
    SummarizeResource,
    AsyncSummarizeResource,
    SummarizeResourceWithRawResponse,
    AsyncSummarizeResourceWithRawResponse,
    SummarizeResourceWithStreamingResponse,
    AsyncSummarizeResourceWithStreamingResponse,
)
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._wrappers import DataWrapper
from ....pagination import SyncBasePage, AsyncBasePage
from .ask_questions import (
    AskQuestionsResource,
    AsyncAskQuestionsResource,
    AskQuestionsResourceWithRawResponse,
    AsyncAskQuestionsResourceWithRawResponse,
    AskQuestionsResourceWithStreamingResponse,
    AsyncAskQuestionsResourceWithStreamingResponse,
)
from .edit_captions import (
    EditCaptionsResource,
    AsyncEditCaptionsResource,
    EditCaptionsResourceWithRawResponse,
    AsyncEditCaptionsResourceWithRawResponse,
    EditCaptionsResourceWithStreamingResponse,
    AsyncEditCaptionsResourceWithStreamingResponse,
)
from ...._base_client import AsyncPaginator, make_request_options
from ....types.robots import JobStatus, job_list_params
from .translate_audio import (
    TranslateAudioResource,
    AsyncTranslateAudioResource,
    TranslateAudioResourceWithRawResponse,
    AsyncTranslateAudioResourceWithRawResponse,
    TranslateAudioResourceWithStreamingResponse,
    AsyncTranslateAudioResourceWithStreamingResponse,
)
from .find_key_moments import (
    FindKeyMomentsResource,
    AsyncFindKeyMomentsResource,
    FindKeyMomentsResourceWithRawResponse,
    AsyncFindKeyMomentsResourceWithRawResponse,
    FindKeyMomentsResourceWithStreamingResponse,
    AsyncFindKeyMomentsResourceWithStreamingResponse,
)
from .analyze_structure import (
    AnalyzeStructureResource,
    AsyncAnalyzeStructureResource,
    AnalyzeStructureResourceWithRawResponse,
    AsyncAnalyzeStructureResourceWithRawResponse,
    AnalyzeStructureResourceWithStreamingResponse,
    AsyncAnalyzeStructureResourceWithStreamingResponse,
)
from .generate_chapters import (
    GenerateChaptersResource,
    AsyncGenerateChaptersResource,
    GenerateChaptersResourceWithRawResponse,
    AsyncGenerateChaptersResourceWithRawResponse,
    GenerateChaptersResourceWithStreamingResponse,
    AsyncGenerateChaptersResourceWithStreamingResponse,
)
from .translate_captions import (
    TranslateCaptionsResource,
    AsyncTranslateCaptionsResource,
    TranslateCaptionsResourceWithRawResponse,
    AsyncTranslateCaptionsResourceWithRawResponse,
    TranslateCaptionsResourceWithStreamingResponse,
    AsyncTranslateCaptionsResourceWithStreamingResponse,
)
from .find_best_thumbnails import (
    FindBestThumbnailsResource,
    AsyncFindBestThumbnailsResource,
    FindBestThumbnailsResourceWithRawResponse,
    AsyncFindBestThumbnailsResourceWithRawResponse,
    FindBestThumbnailsResourceWithStreamingResponse,
    AsyncFindBestThumbnailsResourceWithStreamingResponse,
)
from .generate_contextual_text import (
    GenerateContextualTextResource,
    AsyncGenerateContextualTextResource,
    GenerateContextualTextResourceWithRawResponse,
    AsyncGenerateContextualTextResourceWithRawResponse,
    GenerateContextualTextResourceWithStreamingResponse,
    AsyncGenerateContextualTextResourceWithStreamingResponse,
)
from .generate_premium_captions import (
    GeneratePremiumCaptionsResource,
    AsyncGeneratePremiumCaptionsResource,
    GeneratePremiumCaptionsResourceWithRawResponse,
    AsyncGeneratePremiumCaptionsResourceWithRawResponse,
    GeneratePremiumCaptionsResourceWithStreamingResponse,
    AsyncGeneratePremiumCaptionsResourceWithStreamingResponse,
)
from ....types.robots.job_status import JobStatus
from ....types.robots.job_summary import JobSummary
from .generate_engagement_insights import (
    GenerateEngagementInsightsResource,
    AsyncGenerateEngagementInsightsResource,
    GenerateEngagementInsightsResourceWithRawResponse,
    AsyncGenerateEngagementInsightsResourceWithRawResponse,
    GenerateEngagementInsightsResourceWithStreamingResponse,
    AsyncGenerateEngagementInsightsResourceWithStreamingResponse,
)

__all__ = ["JobsResource", "AsyncJobsResource"]


class JobsResource(SyncAPIResource):
    """List and cancel jobs across all workflows."""

    @cached_property
    def analyze_structure(self) -> AnalyzeStructureResource:
        """
        Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
        """
        return AnalyzeStructureResource(self._client)

    @cached_property
    def ask_questions(self) -> AskQuestionsResource:
        """Ask questions about a video and get structured answers."""
        return AskQuestionsResource(self._client)

    @cached_property
    def generate_chapters(self) -> GenerateChaptersResource:
        """Generate chapters for a video."""
        return GenerateChaptersResource(self._client)

    @cached_property
    def find_key_moments(self) -> FindKeyMomentsResource:
        """Identify key moments in a video."""
        return FindKeyMomentsResource(self._client)

    @cached_property
    def moderate(self) -> ModerateResource:
        """Analyze a video for inappropriate content."""
        return ModerateResource(self._client)

    @cached_property
    def summarize(self) -> SummarizeResource:
        """Generate a title, description, and tags for a video."""
        return SummarizeResource(self._client)

    @cached_property
    def translate_captions(self) -> TranslateCaptionsResource:
        """Translate captions from one language to another."""
        return TranslateCaptionsResource(self._client)

    @cached_property
    def edit_captions(self) -> EditCaptionsResource:
        """
        Edit an existing caption track with find-and-replace edits and optional profanity censoring.
        """
        return EditCaptionsResource(self._client)

    @cached_property
    def find_best_thumbnails(self) -> FindBestThumbnailsResource:
        """
        Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
        """
        return FindBestThumbnailsResource(self._client)

    @cached_property
    def generate_contextual_text(self) -> GenerateContextualTextResource:
        """
        Generate text, such as social posts and blog posts, grounded in a video or audio asset.
        """
        return GenerateContextualTextResource(self._client)

    @cached_property
    def generate_engagement_insights(self) -> GenerateEngagementInsightsResource:
        """
        Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
        """
        return GenerateEngagementInsightsResource(self._client)

    @cached_property
    def generate_premium_captions(self) -> GeneratePremiumCaptionsResource:
        """
        Generate high-quality captions for a Mux asset and upload the result as a text track.
        """
        return GeneratePremiumCaptionsResource(self._client)

    @cached_property
    def translate_audio(self) -> TranslateAudioResource:
        """Translate the audio track to another language."""
        return TranslateAudioResource(self._client)

    @cached_property
    def with_raw_response(self) -> JobsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return JobsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> JobsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return JobsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        asset_id: str | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        status: JobStatus | Omit = omit,
        workflow: Literal[
            "analyze-structure",
            "summarize",
            "generate-contextual-text",
            "moderate",
            "generate-chapters",
            "edit-captions",
            "translate-captions",
            "translate-audio",
            "ask-questions",
            "find-key-moments",
            "generate-engagement-insights",
            "generate-premium-captions",
            "find-best-thumbnails",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncBasePage[JobSummary]:
        """
        Returns a paginated list of Robots jobs, with optional filters for workflow,
        status, and asset_id. Jobs are automatically deleted after 30 days.

        Args:
          asset_id: Filter by Mux asset ID

          limit: Maximum number of jobs to return (default 25, max 100)

          page: Page number (default 1)

          status: Filter by job status

          workflow: Filter by workflow name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/robots/v1/jobs" if self._client._base_url_overridden else "https://api.mux.com/robots/v1/jobs",
            page=SyncBasePage[JobSummary],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "limit": limit,
                        "page": page,
                        "status": status,
                        "workflow": workflow,
                    },
                    job_list_params.JobListParams,
                ),
            ),
            model=JobSummary,
        )

    def cancel(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> JobSummary:
        """
        Cancels a job that is currently pending or processing.

        Args:
          job_id: Robots job ID returned by job creation or listing (rjob\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/jobs/{job_id}/cancel", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[JobSummary]._unwrapper,
            ),
            cast_to=cast(Type[JobSummary], DataWrapper[JobSummary]),
        )


class AsyncJobsResource(AsyncAPIResource):
    """List and cancel jobs across all workflows."""

    @cached_property
    def analyze_structure(self) -> AsyncAnalyzeStructureResource:
        """
        Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
        """
        return AsyncAnalyzeStructureResource(self._client)

    @cached_property
    def ask_questions(self) -> AsyncAskQuestionsResource:
        """Ask questions about a video and get structured answers."""
        return AsyncAskQuestionsResource(self._client)

    @cached_property
    def generate_chapters(self) -> AsyncGenerateChaptersResource:
        """Generate chapters for a video."""
        return AsyncGenerateChaptersResource(self._client)

    @cached_property
    def find_key_moments(self) -> AsyncFindKeyMomentsResource:
        """Identify key moments in a video."""
        return AsyncFindKeyMomentsResource(self._client)

    @cached_property
    def moderate(self) -> AsyncModerateResource:
        """Analyze a video for inappropriate content."""
        return AsyncModerateResource(self._client)

    @cached_property
    def summarize(self) -> AsyncSummarizeResource:
        """Generate a title, description, and tags for a video."""
        return AsyncSummarizeResource(self._client)

    @cached_property
    def translate_captions(self) -> AsyncTranslateCaptionsResource:
        """Translate captions from one language to another."""
        return AsyncTranslateCaptionsResource(self._client)

    @cached_property
    def edit_captions(self) -> AsyncEditCaptionsResource:
        """
        Edit an existing caption track with find-and-replace edits and optional profanity censoring.
        """
        return AsyncEditCaptionsResource(self._client)

    @cached_property
    def find_best_thumbnails(self) -> AsyncFindBestThumbnailsResource:
        """
        Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
        """
        return AsyncFindBestThumbnailsResource(self._client)

    @cached_property
    def generate_contextual_text(self) -> AsyncGenerateContextualTextResource:
        """
        Generate text, such as social posts and blog posts, grounded in a video or audio asset.
        """
        return AsyncGenerateContextualTextResource(self._client)

    @cached_property
    def generate_engagement_insights(self) -> AsyncGenerateEngagementInsightsResource:
        """
        Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
        """
        return AsyncGenerateEngagementInsightsResource(self._client)

    @cached_property
    def generate_premium_captions(self) -> AsyncGeneratePremiumCaptionsResource:
        """
        Generate high-quality captions for a Mux asset and upload the result as a text track.
        """
        return AsyncGeneratePremiumCaptionsResource(self._client)

    @cached_property
    def translate_audio(self) -> AsyncTranslateAudioResource:
        """Translate the audio track to another language."""
        return AsyncTranslateAudioResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncJobsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncJobsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncJobsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncJobsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        asset_id: str | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        status: JobStatus | Omit = omit,
        workflow: Literal[
            "analyze-structure",
            "summarize",
            "generate-contextual-text",
            "moderate",
            "generate-chapters",
            "edit-captions",
            "translate-captions",
            "translate-audio",
            "ask-questions",
            "find-key-moments",
            "generate-engagement-insights",
            "generate-premium-captions",
            "find-best-thumbnails",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[JobSummary, AsyncBasePage[JobSummary]]:
        """
        Returns a paginated list of Robots jobs, with optional filters for workflow,
        status, and asset_id. Jobs are automatically deleted after 30 days.

        Args:
          asset_id: Filter by Mux asset ID

          limit: Maximum number of jobs to return (default 25, max 100)

          page: Page number (default 1)

          status: Filter by job status

          workflow: Filter by workflow name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/robots/v1/jobs" if self._client._base_url_overridden else "https://api.mux.com/robots/v1/jobs",
            page=AsyncBasePage[JobSummary],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "limit": limit,
                        "page": page,
                        "status": status,
                        "workflow": workflow,
                    },
                    job_list_params.JobListParams,
                ),
            ),
            model=JobSummary,
        )

    async def cancel(
        self,
        job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> JobSummary:
        """
        Cancels a job that is currently pending or processing.

        Args:
          job_id: Robots job ID returned by job creation or listing (rjob\\__...).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            ("https://api.mux.com" if not self._client._base_url_overridden else "")
            + path_template("/robots/v1/jobs/{job_id}/cancel", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[JobSummary]._unwrapper,
            ),
            cast_to=cast(Type[JobSummary], DataWrapper[JobSummary]),
        )


class JobsResourceWithRawResponse:
    def __init__(self, jobs: JobsResource) -> None:
        self._jobs = jobs

        self.list = to_raw_response_wrapper(
            jobs.list,
        )
        self.cancel = to_raw_response_wrapper(
            jobs.cancel,
        )

    @cached_property
    def analyze_structure(self) -> AnalyzeStructureResourceWithRawResponse:
        """
        Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
        """
        return AnalyzeStructureResourceWithRawResponse(self._jobs.analyze_structure)

    @cached_property
    def ask_questions(self) -> AskQuestionsResourceWithRawResponse:
        """Ask questions about a video and get structured answers."""
        return AskQuestionsResourceWithRawResponse(self._jobs.ask_questions)

    @cached_property
    def generate_chapters(self) -> GenerateChaptersResourceWithRawResponse:
        """Generate chapters for a video."""
        return GenerateChaptersResourceWithRawResponse(self._jobs.generate_chapters)

    @cached_property
    def find_key_moments(self) -> FindKeyMomentsResourceWithRawResponse:
        """Identify key moments in a video."""
        return FindKeyMomentsResourceWithRawResponse(self._jobs.find_key_moments)

    @cached_property
    def moderate(self) -> ModerateResourceWithRawResponse:
        """Analyze a video for inappropriate content."""
        return ModerateResourceWithRawResponse(self._jobs.moderate)

    @cached_property
    def summarize(self) -> SummarizeResourceWithRawResponse:
        """Generate a title, description, and tags for a video."""
        return SummarizeResourceWithRawResponse(self._jobs.summarize)

    @cached_property
    def translate_captions(self) -> TranslateCaptionsResourceWithRawResponse:
        """Translate captions from one language to another."""
        return TranslateCaptionsResourceWithRawResponse(self._jobs.translate_captions)

    @cached_property
    def edit_captions(self) -> EditCaptionsResourceWithRawResponse:
        """
        Edit an existing caption track with find-and-replace edits and optional profanity censoring.
        """
        return EditCaptionsResourceWithRawResponse(self._jobs.edit_captions)

    @cached_property
    def find_best_thumbnails(self) -> FindBestThumbnailsResourceWithRawResponse:
        """
        Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
        """
        return FindBestThumbnailsResourceWithRawResponse(self._jobs.find_best_thumbnails)

    @cached_property
    def generate_contextual_text(self) -> GenerateContextualTextResourceWithRawResponse:
        """
        Generate text, such as social posts and blog posts, grounded in a video or audio asset.
        """
        return GenerateContextualTextResourceWithRawResponse(self._jobs.generate_contextual_text)

    @cached_property
    def generate_engagement_insights(self) -> GenerateEngagementInsightsResourceWithRawResponse:
        """
        Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
        """
        return GenerateEngagementInsightsResourceWithRawResponse(self._jobs.generate_engagement_insights)

    @cached_property
    def generate_premium_captions(self) -> GeneratePremiumCaptionsResourceWithRawResponse:
        """
        Generate high-quality captions for a Mux asset and upload the result as a text track.
        """
        return GeneratePremiumCaptionsResourceWithRawResponse(self._jobs.generate_premium_captions)

    @cached_property
    def translate_audio(self) -> TranslateAudioResourceWithRawResponse:
        """Translate the audio track to another language."""
        return TranslateAudioResourceWithRawResponse(self._jobs.translate_audio)


class AsyncJobsResourceWithRawResponse:
    def __init__(self, jobs: AsyncJobsResource) -> None:
        self._jobs = jobs

        self.list = async_to_raw_response_wrapper(
            jobs.list,
        )
        self.cancel = async_to_raw_response_wrapper(
            jobs.cancel,
        )

    @cached_property
    def analyze_structure(self) -> AsyncAnalyzeStructureResourceWithRawResponse:
        """
        Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
        """
        return AsyncAnalyzeStructureResourceWithRawResponse(self._jobs.analyze_structure)

    @cached_property
    def ask_questions(self) -> AsyncAskQuestionsResourceWithRawResponse:
        """Ask questions about a video and get structured answers."""
        return AsyncAskQuestionsResourceWithRawResponse(self._jobs.ask_questions)

    @cached_property
    def generate_chapters(self) -> AsyncGenerateChaptersResourceWithRawResponse:
        """Generate chapters for a video."""
        return AsyncGenerateChaptersResourceWithRawResponse(self._jobs.generate_chapters)

    @cached_property
    def find_key_moments(self) -> AsyncFindKeyMomentsResourceWithRawResponse:
        """Identify key moments in a video."""
        return AsyncFindKeyMomentsResourceWithRawResponse(self._jobs.find_key_moments)

    @cached_property
    def moderate(self) -> AsyncModerateResourceWithRawResponse:
        """Analyze a video for inappropriate content."""
        return AsyncModerateResourceWithRawResponse(self._jobs.moderate)

    @cached_property
    def summarize(self) -> AsyncSummarizeResourceWithRawResponse:
        """Generate a title, description, and tags for a video."""
        return AsyncSummarizeResourceWithRawResponse(self._jobs.summarize)

    @cached_property
    def translate_captions(self) -> AsyncTranslateCaptionsResourceWithRawResponse:
        """Translate captions from one language to another."""
        return AsyncTranslateCaptionsResourceWithRawResponse(self._jobs.translate_captions)

    @cached_property
    def edit_captions(self) -> AsyncEditCaptionsResourceWithRawResponse:
        """
        Edit an existing caption track with find-and-replace edits and optional profanity censoring.
        """
        return AsyncEditCaptionsResourceWithRawResponse(self._jobs.edit_captions)

    @cached_property
    def find_best_thumbnails(self) -> AsyncFindBestThumbnailsResourceWithRawResponse:
        """
        Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
        """
        return AsyncFindBestThumbnailsResourceWithRawResponse(self._jobs.find_best_thumbnails)

    @cached_property
    def generate_contextual_text(self) -> AsyncGenerateContextualTextResourceWithRawResponse:
        """
        Generate text, such as social posts and blog posts, grounded in a video or audio asset.
        """
        return AsyncGenerateContextualTextResourceWithRawResponse(self._jobs.generate_contextual_text)

    @cached_property
    def generate_engagement_insights(self) -> AsyncGenerateEngagementInsightsResourceWithRawResponse:
        """
        Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
        """
        return AsyncGenerateEngagementInsightsResourceWithRawResponse(self._jobs.generate_engagement_insights)

    @cached_property
    def generate_premium_captions(self) -> AsyncGeneratePremiumCaptionsResourceWithRawResponse:
        """
        Generate high-quality captions for a Mux asset and upload the result as a text track.
        """
        return AsyncGeneratePremiumCaptionsResourceWithRawResponse(self._jobs.generate_premium_captions)

    @cached_property
    def translate_audio(self) -> AsyncTranslateAudioResourceWithRawResponse:
        """Translate the audio track to another language."""
        return AsyncTranslateAudioResourceWithRawResponse(self._jobs.translate_audio)


class JobsResourceWithStreamingResponse:
    def __init__(self, jobs: JobsResource) -> None:
        self._jobs = jobs

        self.list = to_streamed_response_wrapper(
            jobs.list,
        )
        self.cancel = to_streamed_response_wrapper(
            jobs.cancel,
        )

    @cached_property
    def analyze_structure(self) -> AnalyzeStructureResourceWithStreamingResponse:
        """
        Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
        """
        return AnalyzeStructureResourceWithStreamingResponse(self._jobs.analyze_structure)

    @cached_property
    def ask_questions(self) -> AskQuestionsResourceWithStreamingResponse:
        """Ask questions about a video and get structured answers."""
        return AskQuestionsResourceWithStreamingResponse(self._jobs.ask_questions)

    @cached_property
    def generate_chapters(self) -> GenerateChaptersResourceWithStreamingResponse:
        """Generate chapters for a video."""
        return GenerateChaptersResourceWithStreamingResponse(self._jobs.generate_chapters)

    @cached_property
    def find_key_moments(self) -> FindKeyMomentsResourceWithStreamingResponse:
        """Identify key moments in a video."""
        return FindKeyMomentsResourceWithStreamingResponse(self._jobs.find_key_moments)

    @cached_property
    def moderate(self) -> ModerateResourceWithStreamingResponse:
        """Analyze a video for inappropriate content."""
        return ModerateResourceWithStreamingResponse(self._jobs.moderate)

    @cached_property
    def summarize(self) -> SummarizeResourceWithStreamingResponse:
        """Generate a title, description, and tags for a video."""
        return SummarizeResourceWithStreamingResponse(self._jobs.summarize)

    @cached_property
    def translate_captions(self) -> TranslateCaptionsResourceWithStreamingResponse:
        """Translate captions from one language to another."""
        return TranslateCaptionsResourceWithStreamingResponse(self._jobs.translate_captions)

    @cached_property
    def edit_captions(self) -> EditCaptionsResourceWithStreamingResponse:
        """
        Edit an existing caption track with find-and-replace edits and optional profanity censoring.
        """
        return EditCaptionsResourceWithStreamingResponse(self._jobs.edit_captions)

    @cached_property
    def find_best_thumbnails(self) -> FindBestThumbnailsResourceWithStreamingResponse:
        """
        Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
        """
        return FindBestThumbnailsResourceWithStreamingResponse(self._jobs.find_best_thumbnails)

    @cached_property
    def generate_contextual_text(self) -> GenerateContextualTextResourceWithStreamingResponse:
        """
        Generate text, such as social posts and blog posts, grounded in a video or audio asset.
        """
        return GenerateContextualTextResourceWithStreamingResponse(self._jobs.generate_contextual_text)

    @cached_property
    def generate_engagement_insights(self) -> GenerateEngagementInsightsResourceWithStreamingResponse:
        """
        Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
        """
        return GenerateEngagementInsightsResourceWithStreamingResponse(self._jobs.generate_engagement_insights)

    @cached_property
    def generate_premium_captions(self) -> GeneratePremiumCaptionsResourceWithStreamingResponse:
        """
        Generate high-quality captions for a Mux asset and upload the result as a text track.
        """
        return GeneratePremiumCaptionsResourceWithStreamingResponse(self._jobs.generate_premium_captions)

    @cached_property
    def translate_audio(self) -> TranslateAudioResourceWithStreamingResponse:
        """Translate the audio track to another language."""
        return TranslateAudioResourceWithStreamingResponse(self._jobs.translate_audio)


class AsyncJobsResourceWithStreamingResponse:
    def __init__(self, jobs: AsyncJobsResource) -> None:
        self._jobs = jobs

        self.list = async_to_streamed_response_wrapper(
            jobs.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            jobs.cancel,
        )

    @cached_property
    def analyze_structure(self) -> AsyncAnalyzeStructureResourceWithStreamingResponse:
        """
        Generate coherent metadata, chapters, scenes, and key moments from shared asset evidence.
        """
        return AsyncAnalyzeStructureResourceWithStreamingResponse(self._jobs.analyze_structure)

    @cached_property
    def ask_questions(self) -> AsyncAskQuestionsResourceWithStreamingResponse:
        """Ask questions about a video and get structured answers."""
        return AsyncAskQuestionsResourceWithStreamingResponse(self._jobs.ask_questions)

    @cached_property
    def generate_chapters(self) -> AsyncGenerateChaptersResourceWithStreamingResponse:
        """Generate chapters for a video."""
        return AsyncGenerateChaptersResourceWithStreamingResponse(self._jobs.generate_chapters)

    @cached_property
    def find_key_moments(self) -> AsyncFindKeyMomentsResourceWithStreamingResponse:
        """Identify key moments in a video."""
        return AsyncFindKeyMomentsResourceWithStreamingResponse(self._jobs.find_key_moments)

    @cached_property
    def moderate(self) -> AsyncModerateResourceWithStreamingResponse:
        """Analyze a video for inappropriate content."""
        return AsyncModerateResourceWithStreamingResponse(self._jobs.moderate)

    @cached_property
    def summarize(self) -> AsyncSummarizeResourceWithStreamingResponse:
        """Generate a title, description, and tags for a video."""
        return AsyncSummarizeResourceWithStreamingResponse(self._jobs.summarize)

    @cached_property
    def translate_captions(self) -> AsyncTranslateCaptionsResourceWithStreamingResponse:
        """Translate captions from one language to another."""
        return AsyncTranslateCaptionsResourceWithStreamingResponse(self._jobs.translate_captions)

    @cached_property
    def edit_captions(self) -> AsyncEditCaptionsResourceWithStreamingResponse:
        """
        Edit an existing caption track with find-and-replace edits and optional profanity censoring.
        """
        return AsyncEditCaptionsResourceWithStreamingResponse(self._jobs.edit_captions)

    @cached_property
    def find_best_thumbnails(self) -> AsyncFindBestThumbnailsResourceWithStreamingResponse:
        """
        Sample thumbnails from a Mux Video asset, score them with AI, and select the best thumbnail candidates.
        """
        return AsyncFindBestThumbnailsResourceWithStreamingResponse(self._jobs.find_best_thumbnails)

    @cached_property
    def generate_contextual_text(self) -> AsyncGenerateContextualTextResourceWithStreamingResponse:
        """
        Generate text, such as social posts and blog posts, grounded in a video or audio asset.
        """
        return AsyncGenerateContextualTextResourceWithStreamingResponse(self._jobs.generate_contextual_text)

    @cached_property
    def generate_engagement_insights(self) -> AsyncGenerateEngagementInsightsResourceWithStreamingResponse:
        """
        Analyze viewer engagement patterns to identify high and low engagement moments with AI-powered insights.
        """
        return AsyncGenerateEngagementInsightsResourceWithStreamingResponse(self._jobs.generate_engagement_insights)

    @cached_property
    def generate_premium_captions(self) -> AsyncGeneratePremiumCaptionsResourceWithStreamingResponse:
        """
        Generate high-quality captions for a Mux asset and upload the result as a text track.
        """
        return AsyncGeneratePremiumCaptionsResourceWithStreamingResponse(self._jobs.generate_premium_captions)

    @cached_property
    def translate_audio(self) -> AsyncTranslateAudioResourceWithStreamingResponse:
        """Translate the audio track to another language."""
        return AsyncTranslateAudioResourceWithStreamingResponse(self._jobs.translate_audio)
