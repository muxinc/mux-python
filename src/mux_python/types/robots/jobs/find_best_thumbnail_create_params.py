# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .find_best_thumbnails_job_parameters_param import FindBestThumbnailsJobParametersParam

__all__ = ["FindBestThumbnailCreateParams"]


class FindBestThumbnailCreateParams(TypedDict, total=False):
    parameters: Required[FindBestThumbnailsJobParametersParam]

    passthrough: str
    """Arbitrary string stored with the job and returned in responses.

    Useful for correlating jobs with your own systems.
    """
