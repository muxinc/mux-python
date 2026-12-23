# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from .directive_node_state import DirectiveNodeState
from .directive_run_trigger_source import DirectiveRunTriggerSource

__all__ = ["DirectiveRun"]


class DirectiveRun(BaseModel):
    """A Directive execution for one asset.

    An in-progress run prevents another run of the same Directive on the same asset. This does not guarantee exactly-once execution: a later start after the previous run finishes can create another run.
    """

    id: str
    """Opaque run identifier (drvrun\\__...)."""

    completed_at: Optional[int] = None
    """Terminal Unix timestamp in seconds, or null while in progress."""

    directive_id: str
    """Opaque parent directive identifier (drv\\__...)."""

    node_states: List[DirectiveNodeState]
    """Per-binding state in configuration order.

    Failed and skipped nodes carry a reason.
    """

    started_at: int
    """Run start Unix timestamp in seconds."""

    status: Literal["pending", "dispatching", "running", "waiting", "completed", "partial", "errored"]

    subject_id: str
    """Bare Mux asset ID targeted by the run."""

    trigger_source: Optional[DirectiveRunTriggerSource] = None
    """
    Server-managed run origin: manual for an API start, attachment for an explicit
    asset attachment, or automation for automatic asset selection. Attachment takes
    precedence when the same event also matches automation. An existing run retains
    its origin.
    """
