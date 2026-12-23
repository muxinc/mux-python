# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .generate_contextual_text_word_max_length_param import GenerateContextualTextWordMaxLengthParam
from .generate_contextual_text_character_max_length_param import GenerateContextualTextCharacterMaxLengthParam

__all__ = ["GenerateContextualTextArtifactParam", "MaxLength"]

MaxLength: TypeAlias = Union[GenerateContextualTextCharacterMaxLengthParam, GenerateContextualTextWordMaxLengthParam]


class GenerateContextualTextArtifactParam(TypedDict, total=False):
    """One deliverable, such as a social post, blog post, or newsletter entry.

    Every variant produces each artifact. The channel sets conventions and a default cap, max_length sets the hard cap, and format controls Markdown.
    """

    key: Required[str]
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """

    channel: Literal["generic", "x", "linkedin", "facebook", "instagram", "tiktok", "youtube"]
    """
    Publishing channel whose conventions guide the result and set its default
    length: 300 words for generic and linkedin, 250 words for facebook and youtube,
    100 words for tiktok, 1,500 characters for instagram, and 280 characters for x.
    generic has no platform conventions; its style follows the length cap, and a
    max_length above 600 words produces article-style writing such as a blog post or
    newsletter entry.
    """

    format: Literal["plain", "markdown"]
    """Whether the text may use Markdown syntax. plain contains no Markdown."""

    instructions: str
    """Optional guidance specific to this artifact, such as the deliverable to write.

    Applies in every variant.
    """

    max_length: MaxLength
    """Hard output cap in characters or words.

    Defaults to the channel's cap. Text aims for about 85% of the cap regardless of
    the source's length, so set the length you want rather than relying on the
    default. x is always capped at 280 characters, even with a word cap.
    """
