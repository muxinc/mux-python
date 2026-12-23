# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ...._models import BaseModel
from .analyze_structure_output_steering import AnalyzeStructureOutputSteering

__all__ = ["AnalyzeStructureJobParameters"]


class AnalyzeStructureJobParameters(BaseModel):
    asset_id: str
    """The Mux asset ID of the video to analyze."""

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
    """BCP 47 language code for generated text.

    Auto-detected from available evidence when omitted. Transcript cues and verbatim
    quotes remain in their source language.
    """

    output_steering: Optional[AnalyzeStructureOutputSteering] = None
    """
    Curated controls that restrict Analyze Structure execution or guide its
    generated metadata without exposing raw prompt editing. The scope start is
    inclusive, the end is exclusive, and returned timestamps remain absolute.
    """

    update_asset_chapters: Optional[bool] = None
    """When true, replaces or creates the asset's chapters track after analysis.

    Defaults to false. Best-effort: a chapters-write failure does not fail the
    analysis. Check outputs.asset_updates.chapters for the outcome.
    """

    update_asset_meta: Optional[bool] = None
    """When true, writes the generated title to asset.meta.title after analysis.

    Defaults to false. Best-effort: a metadata-write failure does not fail the
    analysis. Check outputs.asset_updates.title for the outcome.
    """
