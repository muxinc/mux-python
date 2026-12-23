# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from .generate_chapters_output_steering import GenerateChaptersOutputSteering

__all__ = ["GenerateChaptersJobParameters"]


class GenerateChaptersJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to generate chapters for."""

    language_code: Optional[str] = None
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: Optional[str] = None
    """BCP 47 language code for the output chapter titles.

    Auto-detected from the transcript if omitted.
    """

    output_steering: Optional[GenerateChaptersOutputSteering] = None
    """
    Curated output_steering controls for chapter style, granularity, audience, and
    brand terminology. These controls guide model behavior but do not guarantee
    exact output.
    """

    update_asset_chapters: Optional[bool] = None
    """
    When true, the generated chapters are written back to the Mux asset as a
    chapters text track once the job completes, making them deliverable with the
    asset. Overwrites existing chapters: an asset holds a single chapters track, so
    any chapters track already on the asset is deleted and replaced — including one
    in a different language, and one you created yourself. Best-effort — a failed
    write does not fail the job — so check `asset_updates.chapters` in the job
    outputs for the outcome.
    """
