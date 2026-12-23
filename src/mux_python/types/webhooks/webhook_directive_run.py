# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from ..._utils import PropertyInfo
from ..._models import BaseModel

__all__ = [
    "WebhookDirectiveRun",
    "NodeState",
    "NodeStateDirectiveNodeDispatched",
    "NodeStateDirectiveNodeFailed",
    "NodeStateDirectiveNodeWaitingForResources",
    "NodeStateDirectiveNodeWaitingForSourceBindings",
    "NodeStateDirectiveNodeSkipped",
]


class NodeStateDirectiveNodeDispatched(BaseModel):
    job_id: str
    """Workflow job ID (rjob\\__...)."""

    reference_id: str
    """Declared binding reference_id from directive.bindings[]."""

    status: Literal["dispatched"]

    workflow: Literal[
        "analyze-structure",
        "summarize",
        "generate-contextual-text",
        "moderate",
        "generate-chapters",
        "edit-captions",
        "translate-captions",
        "translate-audio",
        "ask-questions",
        "find-key-moments",
        "generate-engagement-insights",
        "generate-premium-captions",
        "find-best-thumbnails",
    ]
    """The Robots workflow for this binding."""


class NodeStateDirectiveNodeFailed(BaseModel):
    reason: str
    """Human-readable diagnostic explaining why the binding didn't dispatch."""

    reference_id: str
    """Declared binding reference_id from directive.bindings[]."""

    status: Literal["failed"]


class NodeStateDirectiveNodeWaitingForResources(BaseModel):
    reference_id: str
    """Declared binding reference_id from directive.bindings[]."""

    status: Literal["waiting_for_resources"]

    workflow: Literal[
        "analyze-structure",
        "summarize",
        "generate-contextual-text",
        "moderate",
        "generate-chapters",
        "edit-captions",
        "translate-captions",
        "translate-audio",
        "ask-questions",
        "find-key-moments",
        "generate-engagement-insights",
        "generate-premium-captions",
        "find-best-thumbnails",
    ]
    """The Robots workflow for this binding."""


class NodeStateDirectiveNodeWaitingForSourceBindings(BaseModel):
    reference_id: str
    """Declared binding reference_id from directive.bindings[]."""

    source_bindings: List[str]
    """
    reference_ids of producer bindings within this directive that must complete
    before this binding can dispatch.
    """

    status: Literal["waiting_for_source_bindings"]

    workflow: Literal[
        "analyze-structure",
        "summarize",
        "generate-contextual-text",
        "moderate",
        "generate-chapters",
        "edit-captions",
        "translate-captions",
        "translate-audio",
        "ask-questions",
        "find-key-moments",
        "generate-engagement-insights",
        "generate-premium-captions",
        "find-best-thumbnails",
    ]
    """The Robots workflow for this binding."""


class NodeStateDirectiveNodeSkipped(BaseModel):
    reason: str
    """Human-readable diagnostic explaining why the binding didn't need to run, e.g.

    the asset already has its output.
    """

    reference_id: str
    """Declared binding reference_id from directive.bindings[]."""

    status: Literal["skipped"]

    workflow: Literal[
        "analyze-structure",
        "summarize",
        "generate-contextual-text",
        "moderate",
        "generate-chapters",
        "edit-captions",
        "translate-captions",
        "translate-audio",
        "ask-questions",
        "find-key-moments",
        "generate-engagement-insights",
        "generate-premium-captions",
        "find-best-thumbnails",
    ]
    """The Robots workflow for this binding."""


NodeState: TypeAlias = Annotated[
    Union[
        NodeStateDirectiveNodeDispatched,
        NodeStateDirectiveNodeFailed,
        NodeStateDirectiveNodeWaitingForResources,
        NodeStateDirectiveNodeWaitingForSourceBindings,
        NodeStateDirectiveNodeSkipped,
    ],
    PropertyInfo(discriminator="status"),
]


class WebhookDirectiveRun(BaseModel):
    """Version 1 directive run delivered in the Mux webhook event data field."""

    id: str
    """Opaque run identifier (drvrun\\__...)."""

    completed_at: Optional[int] = None
    """Terminal Unix timestamp in seconds, or null while in progress."""

    directive_id: str
    """Opaque parent directive identifier (drv\\__...)."""

    node_states: List[NodeState]
    """Per-binding state in configuration order.

    Failed and skipped nodes carry a reason.
    """

    started_at: int
    """Run start Unix timestamp in seconds."""

    status: Literal["pending", "dispatching", "running", "waiting", "completed", "partial", "errored"]

    subject_id: str
    """Bare Mux asset ID targeted by the run."""

    trigger_source: Optional[Literal["manual", "attachment", "automation"]] = None
    """
    Server-managed run origin: manual for an API start, attachment for an explicit
    asset attachment, or automation for automatic asset selection. Attachment takes
    precedence when the same event also matches automation. An existing run retains
    its origin.
    """
