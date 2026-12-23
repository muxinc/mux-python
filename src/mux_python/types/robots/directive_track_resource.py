# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from ..._utils import PropertyInfo
from ..._models import BaseModel

__all__ = [
    "DirectiveTrackResource",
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


class SourceDirectiveSourceExternal(BaseModel):
    """Wait for an externally produced resource to become ready."""

    via: Literal["external"]


class SourceDirectiveSourceRequired(BaseModel):
    """Require the resource to be ready when the run starts."""

    via: Literal["required"]


class SourceDirectiveSourceWorkflow(BaseModel):
    """Wait for the declared producer binding and its resource."""

    binding: str
    """
    The reference_id of the workflow binding in this directive that produces the
    resource.
    """

    via: Literal["workflow"]


class SourceDirectiveSourceGenerateSubtitlesParameters(BaseModel):
    """Parameters for the generate_subtitles engine action."""

    language_code: Optional[str] = None
    """BCP 47 language code for the generated subtitles (e.g.

    "en"). Defaults to "auto", which detects the language from the audio.
    """

    source_audio_language_code: Optional[str] = None
    """BCP 47 language code of the audio track to transcribe.

    When omitted, the first audio track on the asset is used.
    """


class SourceDirectiveSourceGenerateSubtitles(BaseModel):
    """Generate subtitles from the asset audio."""

    action: Literal["generate_subtitles"]

    via: Literal["mux_api"]

    parameters: Optional[SourceDirectiveSourceGenerateSubtitlesParameters] = None
    """Parameters for the generate_subtitles engine action."""


class SourceDirectiveSourceCreateTrackParameters(BaseModel):
    """Parameters for the create_track engine action."""

    language_code: str
    """BCP 47 language code of the track (e.g. "en")."""

    type: Literal["text", "audio"]
    """The kind of track to create. "text" tracks are ingested as subtitles."""

    url: str
    """Publicly reachable URL of the track file to ingest."""


class SourceDirectiveSourceCreateTrack(BaseModel):
    """Ingest a text subtitle track or audio track from a URL."""

    action: Literal["create_track"]

    parameters: SourceDirectiveSourceCreateTrackParameters
    """Parameters for the create_track engine action."""

    via: Literal["mux_api"]


class SourceDirectiveSourceGenerateShotsParameters(BaseModel):
    """Parameters for the generate_shots engine action."""

    image_source: Optional[Literal["create_storyboards", "use_shot_midpoint"]] = None
    """How shot images are derived. Defaults to "create_storyboards"."""


class SourceDirectiveSourceGenerateShots(BaseModel):
    """Generate the asset shot-detection output."""

    action: Literal["generate_shots"]

    via: Literal["mux_api"]

    parameters: Optional[SourceDirectiveSourceGenerateShotsParameters] = None
    """Parameters for the generate_shots engine action."""


Source: TypeAlias = Annotated[
    Union[
        SourceDirectiveSourceExternal,
        SourceDirectiveSourceRequired,
        SourceDirectiveSourceWorkflow,
        SourceDirectiveSourceGenerateSubtitles,
        SourceDirectiveSourceCreateTrack,
        SourceDirectiveSourceGenerateShots,
    ],
    PropertyInfo(discriminator="via"),
]


class DirectiveTrackResource(BaseModel):
    kind: Literal["subtitles", "audio"]
    """Match subtitle text tracks or audio tracks.

    Other text track types are not eligible.
    """

    reference_id: str
    """Customer-chosen resource identifier, unique within resources.

    Binding `inputs` entries reference this handle.
    """

    type: Literal["video.asset.track"]
    """A caption or audio track on the asset."""

    language_code: Optional[str] = None
    """BCP 47 language code the track must match (e.g.

    "en"). When omitted, any language of the declared kind matches.
    """

    source: Optional[Source] = None
    """How the resource is materialized. Defaults to an external source."""
