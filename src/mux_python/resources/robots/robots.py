# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._compat import cached_property
from .jobs.jobs import (
    JobsResource,
    AsyncJobsResource,
    JobsResourceWithRawResponse,
    AsyncJobsResourceWithRawResponse,
    JobsResourceWithStreamingResponse,
    AsyncJobsResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from .directives.directives import (
    DirectivesResource,
    AsyncDirectivesResource,
    DirectivesResourceWithRawResponse,
    AsyncDirectivesResourceWithRawResponse,
    DirectivesResourceWithStreamingResponse,
    AsyncDirectivesResourceWithStreamingResponse,
)

__all__ = ["RobotsResource", "AsyncRobotsResource"]


class RobotsResource(SyncAPIResource):
    @cached_property
    def jobs(self) -> JobsResource:
        """List and cancel jobs across all workflows."""
        return JobsResource(self._client)

    @cached_property
    def directives(self) -> DirectivesResource:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return DirectivesResource(self._client)

    @cached_property
    def with_raw_response(self) -> RobotsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return RobotsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RobotsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return RobotsResourceWithStreamingResponse(self)


class AsyncRobotsResource(AsyncAPIResource):
    @cached_property
    def jobs(self) -> AsyncJobsResource:
        """List and cancel jobs across all workflows."""
        return AsyncJobsResource(self._client)

    @cached_property
    def directives(self) -> AsyncDirectivesResource:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return AsyncDirectivesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncRobotsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/muxinc/mux-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRobotsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRobotsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/muxinc/mux-python#with_streaming_response
        """
        return AsyncRobotsResourceWithStreamingResponse(self)


class RobotsResourceWithRawResponse:
    def __init__(self, robots: RobotsResource) -> None:
        self._robots = robots

    @cached_property
    def jobs(self) -> JobsResourceWithRawResponse:
        """List and cancel jobs across all workflows."""
        return JobsResourceWithRawResponse(self._robots.jobs)

    @cached_property
    def directives(self) -> DirectivesResourceWithRawResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return DirectivesResourceWithRawResponse(self._robots.directives)


class AsyncRobotsResourceWithRawResponse:
    def __init__(self, robots: AsyncRobotsResource) -> None:
        self._robots = robots

    @cached_property
    def jobs(self) -> AsyncJobsResourceWithRawResponse:
        """List and cancel jobs across all workflows."""
        return AsyncJobsResourceWithRawResponse(self._robots.jobs)

    @cached_property
    def directives(self) -> AsyncDirectivesResourceWithRawResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return AsyncDirectivesResourceWithRawResponse(self._robots.directives)


class RobotsResourceWithStreamingResponse:
    def __init__(self, robots: RobotsResource) -> None:
        self._robots = robots

    @cached_property
    def jobs(self) -> JobsResourceWithStreamingResponse:
        """List and cancel jobs across all workflows."""
        return JobsResourceWithStreamingResponse(self._robots.jobs)

    @cached_property
    def directives(self) -> DirectivesResourceWithStreamingResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return DirectivesResourceWithStreamingResponse(self._robots.directives)


class AsyncRobotsResourceWithStreamingResponse:
    def __init__(self, robots: AsyncRobotsResource) -> None:
        self._robots = robots

    @cached_property
    def jobs(self) -> AsyncJobsResourceWithStreamingResponse:
        """List and cancel jobs across all workflows."""
        return AsyncJobsResourceWithStreamingResponse(self._robots.jobs)

    @cached_property
    def directives(self) -> AsyncDirectivesResourceWithStreamingResponse:
        """
        Define which Robots workflows should run against Mux assets, and under what conditions.
        """
        return AsyncDirectivesResourceWithStreamingResponse(self._robots.directives)
