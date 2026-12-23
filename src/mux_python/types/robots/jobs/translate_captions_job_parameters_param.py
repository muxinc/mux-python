# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ...._types import SequenceNotStr
from .translate_captions_replace_existing_tracks import TranslateCaptionsReplaceExistingTracks

__all__ = ["TranslateCaptionsJobParametersParam"]


class TranslateCaptionsJobParametersParam(TypedDict, total=False):
    asset_id: Required[str]
    """The Mux asset ID of the video whose captions will be translated."""

    output_language_code: Required[str]
    """BCP 47 language code for the translated output (e.g.

    "es", "ja"). Unless replace_existing_tracks allows replacement, the asset must
    not already have a text track for this language.
    """

    track_id: Required[str]
    """Mux text track ID of the source captions.

    Must identify a ready subtitle track, or the single ready legacy text transcript
    without subtitle metadata on an audio-only asset. A missing or unready source is
    rejected.
    """

    never_translate: SequenceNotStr[str]
    """
    Best-effort list of terms (brand names, proper nouns) to preserve verbatim in
    the translated captions. Does not guarantee exact output. Terms must not contain
    '<' or '>', invisible characters, or characters altered by Unicode
    normalization.
    """

    replace_existing_tracks: TranslateCaptionsReplaceExistingTracks
    """
    What to do when the asset already has a text track in the same language as, or
    with the same name as, the translated track. Defaults to `fail`, which rejects
    the request before any translation is billed. `replace_all` deletes every such
    track first. `replace_generated` deletes only Mux Video auto-generated tracks
    and rejects if an uploaded track is in the way. Any value other than `fail`
    requires `upload_to_mux` to be true. Existing tracks are matched by language
    ignoring region subtags, and by name ignoring case, in any status.
    """

    track_name: str
    """Name for the translated Mux text track.

    Defaults to "{Language} (Auto-translated)", e.g. "Spanish (Auto-translated)".
    Mux requires text track names to be unique on an asset, and an existing track
    with this name is handled according to `replace_existing_tracks`.
    """

    upload_to_mux: bool
    """
    Whether to upload the translated VTT and attach it as a text track on the Mux
    asset. Defaults to true.
    """
