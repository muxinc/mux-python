# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from ...._utils import PropertyInfo
from ...._models import BaseModel
from .generate_contextual_text_word_max_length import GenerateContextualTextWordMaxLength
from .generate_contextual_text_character_max_length import GenerateContextualTextCharacterMaxLength

__all__ = ["GenerateContextualTextArtifact", "MaxLength"]

MaxLength: TypeAlias = Annotated[
    Union[GenerateContextualTextCharacterMaxLength, GenerateContextualTextWordMaxLength],
    PropertyInfo(discriminator="unit"),
]


class GenerateContextualTextArtifact(BaseModel):
    """One deliverable, such as a social post, blog post, or newsletter entry.

    Every variant produces each artifact. The channel sets conventions and a default cap, max_length sets the hard cap, and format controls Markdown.
    """

    key: str
    """
    Customer-chosen lowercase snake_case identifier used to correlate requested and
    returned content.
    """

    channel: Optional[Literal["generic", "x", "linkedin", "facebook", "instagram", "tiktok", "youtube"]] = None
    """
    Publishing channel whose conventions guide the result and set its default
    length: 300 words for generic and linkedin, 250 words for facebook and youtube,
    100 words for tiktok, 1,500 characters for instagram, and 280 characters for x.
    generic has no platform conventions; its style follows the length cap, and a
    max_length above 600 words produces article-style writing such as a blog post or
    newsletter entry.
    """

    format: Optional[Literal["plain", "markdown"]] = None
    """Whether the text may use Markdown syntax. plain contains no Markdown."""

    instructions: Optional[str] = None
    """Optional guidance specific to this artifact, such as the deliverable to write.

    Applies in every variant.
    """

    max_length: Optional[MaxLength] = None
    """Hard output cap in characters or words.

    Defaults to the channel's cap. Text aims for about 85% of the cap regardless of
    the source's length, so set the length you want rather than relying on the
    default. x is always capped at 280 characters, even with a word cap.
    """
