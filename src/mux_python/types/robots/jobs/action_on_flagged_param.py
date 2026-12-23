# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["ActionOnFlaggedParam"]


class ActionOnFlaggedParam(TypedDict, total=False):
    """Optional action taken automatically when exceeds_threshold is true.

    When omitted, the job only reports scores and takes no action. Note: in a directive run that targets the same asset with other workflows, deleting playback IDs can break sibling workflows that need a playback ID.
    """

    action: Required[Literal["delete_playback_ids"]]
    """Action to take when exceeds_threshold is true.

    "delete_playback_ids" deletes every playback ID on the asset, making it
    unplayable while preserving the underlying asset so it can be re-published or
    reviewed.
    """
