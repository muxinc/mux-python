# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union
from typing_extensions import Literal, Annotated, TypeAlias

from ...._utils import PropertyInfo
from ...._models import BaseModel

__all__ = [
    "DirectiveNodeState",
    "DirectiveNodeDispatched",
    "DirectiveNodeFailed",
    "DirectiveNodeWaitingForResources",
    "DirectiveNodeWaitingForSourceBindings",
    "DirectiveNodeSkipped",
]


class DirectiveNodeDispatched(BaseModel):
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


class DirectiveNodeFailed(BaseModel):
    reason: str
    """Human-readable diagnostic explaining why the binding didn't dispatch."""

    reference_id: str
    """Declared binding reference_id from directive.bindings[]."""

    status: Literal["failed"]


class DirectiveNodeWaitingForResources(BaseModel):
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


class DirectiveNodeWaitingForSourceBindings(BaseModel):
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


class DirectiveNodeSkipped(BaseModel):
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


DirectiveNodeState: TypeAlias = Annotated[
    Union[
        DirectiveNodeDispatched,
        DirectiveNodeFailed,
        DirectiveNodeWaitingForResources,
        DirectiveNodeWaitingForSourceBindings,
        DirectiveNodeSkipped,
    ],
    PropertyInfo(discriminator="status"),
]
