# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

from ...._types import SequenceNotStr
from .edit_captions_speaker_replacement_param import EditCaptionsSpeakerReplacementParam

__all__ = ["EditCaptionsJobParametersParam", "AutoCensorProfanity", "Replacement"]


class AutoCensorProfanity(TypedDict, total=False):
    """
    Optional LLM-driven profanity detection and censorship rules applied to the selected caption track.
    """

    always_censor: SequenceNotStr[str]
    """
    Additional words or short phrases that should always be censored even if the
    model does not detect them.
    """

    detection_method: Literal["llm"]
    """How profanity is detected.

    Currently only `llm` is supported, which uses an LLM to identify profanity in
    cue text.
    """

    mode: Literal["blank", "remove", "mask"]
    """
    Replacement strategy for detected profanity: blank inserts bracketed
    underscores, remove drops the match, and mask replaces characters with question
    marks. Defaults to "blank".
    """

    never_censor: SequenceNotStr[str]
    """
    Words or short phrases that should never be censored even if the model flags
    them.
    """


class Replacement(TypedDict, total=False):
    find: Required[str]
    """Exact word or phrase to replace in cue text."""

    replace: Required[str]
    """Replacement text to insert when a match is found.

    Use an empty string to delete the match.
    """

    case_sensitive: bool
    """When true, `find` is matched only with exact case.

    Defaults to false (case-insensitive matching), so "gonna" also matches "Gonna"
    and "GONNA".
    """


class EditCaptionsJobParametersParam(TypedDict, total=False):
    asset_id: Required[str]
    """The Mux asset ID whose existing text track should be edited."""

    track_id: Required[str]
    """Mux text track ID of the source captions.

    Must identify a ready subtitle track, or the single ready legacy text transcript
    without subtitle metadata on an audio-only asset. A missing or unready source is
    rejected.
    """

    auto_censor_profanity: AutoCensorProfanity
    """
    Optional LLM-driven profanity detection and censorship rules applied to the
    selected caption track.
    """

    replace_existing_tracks: Literal["replace", "fail"]
    """What to do with the source track.

    Defaults to `replace`: the source is deleted and the edited track takes its
    place under the same name, language and closed-captions setting; no other track
    is touched, and the source is restored if the edited track can't be added.
    `fail` deletes nothing and adds the edited track alongside the source, so it
    requires a `track_name` different from the source's. Either way the request is
    rejected if a track other than the source already has the edited track's name.
    `replace` requires `upload_to_mux` to be true.
    """

    replacements: Iterable[Replacement]
    """Optional static word or phrase replacements applied directly to cue text."""

    speaker_replacements: Iterable[EditCaptionsSpeakerReplacementParam]
    """Optional replacements for bracketed speaker labels at the start of caption cues.

    Values omit the surrounding square brackets, and matching spoken text is not
    changed.
    """

    track_name: str
    """Name for the edited Mux text track.

    Defaults to the source track's name. Required and must differ from the source's
    name when `replace_existing_tracks` is `fail`. Mux requires text track names to
    be unique on an asset.
    """

    upload_to_mux: bool
    """Whether to upload the edited VTT back to the Mux asset as a text track.

    Defaults to true.
    """
