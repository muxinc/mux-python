# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .find_best_thumbnails_output_steering_param import FindBestThumbnailsOutputSteeringParam

__all__ = ["FindBestThumbnailsJobParametersParam"]


class FindBestThumbnailsJobParametersParam(TypedDict, total=False):
    asset_id: Required[str]
    """The Mux asset ID of the video to find thumbnails for."""

    max_thumbnails: int
    """Maximum number of candidate thumbnails to return (1-5). Defaults to 5."""

    output_steering: FindBestThumbnailsOutputSteeringParam
    """
    Curated output_steering controls for execution scope, thumbnail scoring
    strategy, explicit user intent, audience, campaign style, and scoring
    priorities. Scope is enforced; other controls guide model behavior but do not
    guarantee exact output.
    """

    update_asset_thumbnail: bool
    """
    When true, the highest-scoring thumbnail's timestamp is written to the Mux
    asset's thumbnail_time once the job completes, making that frame the asset's
    default poster image. The new thumbnail will appear for some clients sooner than
    others, depending on local cache settings. Defaults to false.
    """
