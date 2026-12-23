# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ...._models import BaseModel
from .summarize_output_steering import SummarizeOutputSteering

__all__ = ["SummarizeJobParameters"]


class SummarizeJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to summarize."""

    description_length: Optional[int] = None
    """Maximum description length in words."""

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
    """BCP 47 language code for the generated summary output (e.g.

    "en", "fr", "ja"). Auto-detected from the transcript if omitted.
    """

    output_steering: Optional[SummarizeOutputSteering] = None
    """
    Curated output_steering controls for execution scope, summary style, audience,
    brand terminology, and tag taxonomy. Scope is enforced; other controls guide
    model behavior but do not guarantee exact output.
    """

    tag_count: Optional[int] = None
    """Maximum number of tags to include in the generated output. Defaults to 10."""

    title_length: Optional[int] = None
    """Maximum title length in words."""

    tone: Optional[Literal["neutral", "playful", "professional"]] = None
    """Tone for the generated summary.

    "neutral" for straightforward analysis, "playful" for witty and conversational,
    "professional" for executive-level reporting.
    """

    update_asset_meta: Optional[bool] = None
    """
    When true, the generated title is written to the Mux asset's metadata
    (asset.meta.title) once the summary completes. Defaults to false. Best-effort: a
    metadata-write failure does not fail the summary. Check
    outputs.asset_updates.title for the outcome.
    """
