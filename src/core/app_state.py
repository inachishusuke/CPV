"""Application-level source-of-truth contract frozen by T1."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Mapping

from src.core.contracts import PointCloud, RenderScene

WorkflowSettings = Mapping[str, object]
AppError = object


@dataclass(slots=True)
class AppState:
    """Minimum app-level state required by the frozen MVP contracts."""

    active_point_cloud: PointCloud | None = None
    active_render_scene: RenderScene | None = None
    workflow_settings: WorkflowSettings = field(default_factory=dict)
    status: str = "idle"
    error: AppError | None = None

    def __post_init__(self) -> None:
        # Copy caller-owned mappings so app state does not retain shared mutable dicts.
        self.workflow_settings = dict(self.workflow_settings)

    @property
    def has_active_point_cloud(self) -> bool:
        """Report whether application truth currently references source data."""

        return self.active_point_cloud is not None

    def cleared_error(self) -> "AppState":
        """Return a copy with the error slot reset without changing other state."""

        return replace(self, error=None)

    def with_updates(self, **changes: object) -> "AppState":
        """Produce a new app-state snapshot while preserving the frozen field names."""

        return replace(self, **changes)
