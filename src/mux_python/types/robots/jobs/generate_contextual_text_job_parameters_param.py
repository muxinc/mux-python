# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .generate_contextual_text_variant_param import GenerateContextualTextVariantParam
from .generate_contextual_text_artifact_param import GenerateContextualTextArtifactParam
from .generate_contextual_text_output_steering_param import GenerateContextualTextOutputSteeringParam

__all__ = ["GenerateContextualTextJobParametersParam"]


class GenerateContextualTextJobParametersParam(TypedDict, total=False):
    artifacts: Required[Iterable[GenerateContextualTextArtifactParam]]
    """The deliverables to create.

    Every variant produces each artifact. Supports 1-5 artifacts with unique keys.
    """

    asset_id: Required[str]
    """The Mux asset ID whose transcript grounds the generated text."""

    variants: Required[Iterable[GenerateContextualTextVariantParam]]
    """Named versions of the complete artifact set.

    Every variant produces every artifact. Supports 1-5 variants with unique keys.
    """

    language_code: str
    """BCP 47 language code of the caption source.

    An explicit language must match a ready source exactly, including case; for
    example, en does not match en-US. Translation target exclusion and track
    replacement instead compare base languages case-insensitively. When omitted,
    automatic selection applies. Uses the first ready subtitle in asset track order
    without English preference. Audio-only assets with one ready text track lacking
    subtitle metadata can use that legacy transcript.
    """

    output_language_code: str
    """BCP 47 language code for generated text.

    Defaults to the selected transcript track's language when available.
    """

    output_steering: GenerateContextualTextOutputSteeringParam
    """Curated controls that apply to every generated artifact in every variant.

    Scope bounds execution; the other fields are best-effort writing guidance. To
    vary voice or audience between variants, use variant instructions.
    """

    use_shots: bool
    """
    When true for a video asset, generate or reuse Mux shots and attach a bounded
    sample of shot frames as additional visual evidence. Video assets always include
    a storyboard; the transcript remains authoritative. Not supported for audio-only
    assets.
    """
