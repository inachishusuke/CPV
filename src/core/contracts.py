"""Shared contract skeletons frozen by T1."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping, Protocol, runtime_checkable

MetadataMap = Mapping[str, object]
ToggleMap = Mapping[str, bool]


@runtime_checkable
class PointCloud(Protocol):
    """Canonical source-oriented dataset contract marker."""


@runtime_checkable
class RenderScene(Protocol):
    """Canonical render-scene contract marker."""


@runtime_checkable
class ViewerState(Protocol):
    """Desktop-view-only transient-state contract marker."""


@runtime_checkable
class SceneBuilder(Protocol):
    """Scene-layer-owned builder contract marker."""


@dataclass(frozen=True, slots=True)
class RenderViewOptions:
    """View configuration kept separate from RenderScene."""

    coloring_mode: str = "rgb"
    point_size: float = 1.0
    toggles: ToggleMap = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ProcessingDiagnostics:
    """Diagnostics and metadata kept separate from target payloads."""

    messages: tuple[str, ...] = ()
    metadata: MetadataMap = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ProcessingResult:
    """Processing outputs split by downstream target."""

    display_output: object | None = None
    export_output: object | None = None
    diagnostics: ProcessingDiagnostics = field(default_factory=ProcessingDiagnostics)


__all__ = [
    "MetadataMap",
    "PointCloud",
    "ProcessingDiagnostics",
    "ProcessingResult",
    "RenderScene",
    "RenderViewOptions",
    "SceneBuilder",
    "ToggleMap",
    "ViewerState",
]
