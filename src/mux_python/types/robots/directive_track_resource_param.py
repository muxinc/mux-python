# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = [
    "DirectiveTrackResourceParam",
    "Source",
    "SourceDirectiveSourceExternal",
    "SourceDirectiveSourceRequired",
    "SourceDirectiveSourceWorkflow",
    "SourceDirectiveSourceGenerateSubtitles",
    "SourceDirectiveSourceGenerateSubtitlesParameters",
    "SourceDirectiveSourceCreateTrack",
    "SourceDirectiveSourceCreateTrackParameters",
    "SourceDirectiveSourceGenerateShots",
    "SourceDirectiveSourceGenerateShotsParameters",
]


class SourceDirectiveSourceExternal(TypedDict, total=False):
    """Wait for an externally produced resource to become ready."""

    via: Required[Literal["external"]]


class SourceDirectiveSourceRequired(TypedDict, total=False):
    """Require the resource to be ready when the run starts."""

    via: Required[Literal["required"]]


class SourceDirectiveSourceWorkflow(TypedDict, total=False):
    """Wait for the declared producer binding and its resource."""

    binding: Required[str]
    """
    The reference_id of the workflow binding in this directive that produces the
    resource.
    """

    via: Required[Literal["workflow"]]


class SourceDirectiveSourceGenerateSubtitlesParameters(TypedDict, total=False):
    """Parameters for the generate_subtitles engine action."""

    language_code: str
    """BCP 47 language code for the generated subtitles (e.g.

    "en"). Defaults to "auto", which detects the language from the audio.
    """

    source_audio_language_code: str
    """BCP 47 language code of the audio track to transcribe.

    When omitted, the first audio track on the asset is used.
    """


class SourceDirectiveSourceGenerateSubtitles(TypedDict, total=False):
    """Generate subtitles from the asset audio."""

    action: Required[Literal["generate_subtitles"]]

    via: Required[Literal["mux_api"]]

    parameters: SourceDirectiveSourceGenerateSubtitlesParameters
    """Parameters for the generate_subtitles engine action."""


class SourceDirectiveSourceCreateTrackParameters(TypedDict, total=False):
    """Parameters for the create_track engine action."""

    language_code: Required[str]
    """BCP 47 language code of the track (e.g. "en")."""

    type: Required[Literal["text", "audio"]]
    """The kind of track to create. "text" tracks are ingested as subtitles."""

    url: Required[str]
    """Publicly reachable URL of the track file to ingest."""


class SourceDirectiveSourceCreateTrack(TypedDict, total=False):
    """Ingest a text subtitle track or audio track from a URL."""

    action: Required[Literal["create_track"]]

    parameters: Required[SourceDirectiveSourceCreateTrackParameters]
    """Parameters for the create_track engine action."""

    via: Required[Literal["mux_api"]]


class SourceDirectiveSourceGenerateShotsParameters(TypedDict, total=False):
    """Parameters for the generate_shots engine action."""

    image_source: Literal["create_storyboards", "use_shot_midpoint"]
    """How shot images are derived. Defaults to "create_storyboards"."""


class SourceDirectiveSourceGenerateShots(TypedDict, total=False):
    """Generate the asset shot-detection output."""

    action: Required[Literal["generate_shots"]]

    via: Required[Literal["mux_api"]]

    parameters: SourceDirectiveSourceGenerateShotsParameters
    """Parameters for the generate_shots engine action."""


Source: TypeAlias = Union[
    SourceDirectiveSourceExternal,
    SourceDirectiveSourceRequired,
    SourceDirectiveSourceWorkflow,
    SourceDirectiveSourceGenerateSubtitles,
    SourceDirectiveSourceCreateTrack,
    SourceDirectiveSourceGenerateShots,
]


class DirectiveTrackResourceParam(TypedDict, total=False):
    kind: Required[Literal["subtitles", "audio"]]
    """Match subtitle text tracks or audio tracks.

    Other text track types are not eligible.
    """

    reference_id: Required[str]
    """Customer-chosen resource identifier, unique within resources.

    Binding `inputs` entries reference this handle.
    """

    type: Required[Literal["video.asset.track"]]
    """A caption or audio track on the asset."""

    language_code: str
    """BCP 47 language code the track must match (e.g.

    "en"). When omitted, any language of the declared kind matches.
    """

    source: Source
    """How the resource is materialized. Defaults to an external source."""
