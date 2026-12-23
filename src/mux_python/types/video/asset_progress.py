# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["AssetProgress"]


class AssetProgress(BaseModel):
    """Detailed state information about the asset ingest process."""

    progress: float
    """Represents the estimated completion percentage.

    Returns `0 - 100` when in `ingesting`, `transcoding`, `optimizing`, or
    `completed` state, and `-1` when in `live` or `errored` state.
    """

    state: Literal["ingesting", "transcoding", "optimizing", "completed", "live", "errored"]
    """The detailed state of the asset ingest process.

    This field is useful for relaying more granular processing information to end
    users when a
    [non-standard input is encountered](https://www.mux.com/docs/guides/minimize-processing-time#non-standard-input).

    - `ingesting`: Asset is being ingested (initial processing before or after
      transcoding). While in this state, the `progress` percentage will be 0.
    - `transcoding`: Asset is undergoing non-standard transcoding. For assets with a
      `delivery_profile` of `hls_podcast`, the `progress` percentage runs from 0 to
      50 while transcoding.
    - `optimizing`: Asset is finishing additional processing its `delivery_profile`
      requires, such as measuring each rendition's bitrate for `hls_podcast` assets.
      `status` stays `preparing`, and the `progress` percentage runs from 50 to 100.
    - `completed`: Asset processing is complete (`status` is `ready`). While in this
      state, the `progress` percentage will be 100.
    - `live`: Asset is a live stream currently in progress. While in this state, the
      `progress` percentage will be -1.
    - `errored`: Asset has encountered an error (`status` is `errored`). While in
      this state, the `progress` percentage will be -1.
    """
