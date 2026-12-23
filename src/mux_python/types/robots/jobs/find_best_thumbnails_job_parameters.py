# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from .find_best_thumbnails_output_steering import FindBestThumbnailsOutputSteering

__all__ = ["FindBestThumbnailsJobParameters"]


class FindBestThumbnailsJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to find thumbnails for."""

    max_thumbnails: Optional[int] = None
    """Maximum number of candidate thumbnails to return (1-5). Defaults to 5."""

    output_steering: Optional[FindBestThumbnailsOutputSteering] = None
    """
    Curated output_steering controls for execution scope, thumbnail scoring
    strategy, explicit user intent, audience, campaign style, and scoring
    priorities. Scope is enforced; other controls guide model behavior but do not
    guarantee exact output.
    """

    update_asset_thumbnail: Optional[bool] = None
    """
    When true, the highest-scoring thumbnail's timestamp is written to the Mux
    asset's thumbnail_time once the job completes, making that frame the asset's
    default poster image. The new thumbnail will appear for some clients sooner than
    others, depending on local cache settings. Defaults to false.
    """
