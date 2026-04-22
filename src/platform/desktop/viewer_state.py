"""Desktop-view-only transient state."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DesktopViewerState:
    """Transient camera and viewport state for desktop rendering only."""

    focus_point: tuple[float, float, float] = (0.0, 0.0, 0.0)
    pan_offset: tuple[float, float] = (0.0, 0.0)
    zoom: float = 1.0
    viewport_size: tuple[int, int] = (800, 600)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "focus_point",
            (
                float(self.focus_point[0]),
                float(self.focus_point[1]),
                float(self.focus_point[2]),
            ),
        )
        object.__setattr__(
            self,
            "pan_offset",
            (float(self.pan_offset[0]), float(self.pan_offset[1])),
        )
        object.__setattr__(self, "zoom", float(self.zoom))
        object.__setattr__(
            self,
            "viewport_size",
            (int(self.viewport_size[0]), int(self.viewport_size[1])),
        )
        if self.zoom <= 0:
            raise ValueError("zoom must be positive")
        if self.viewport_size[0] <= 0 or self.viewport_size[1] <= 0:
            raise ValueError("viewport_size must contain positive dimensions")

    def with_pan(self, dx: float, dy: float) -> "DesktopViewerState":
        """Return a panned viewer-state snapshot."""

        return DesktopViewerState(
            focus_point=self.focus_point,
            pan_offset=(self.pan_offset[0] + float(dx), self.pan_offset[1] + float(dy)),
            zoom=self.zoom,
            viewport_size=self.viewport_size,
        )

    def with_zoom(self, zoom: float) -> "DesktopViewerState":
        """Return a zoom-adjusted viewer-state snapshot."""

        return DesktopViewerState(
            focus_point=self.focus_point,
            pan_offset=self.pan_offset,
            zoom=zoom,
            viewport_size=self.viewport_size,
        )

    def with_viewport(self, width: int, height: int) -> "DesktopViewerState":
        """Return a viewport-resized viewer-state snapshot."""

        return DesktopViewerState(
            focus_point=self.focus_point,
            pan_offset=self.pan_offset,
            zoom=self.zoom,
            viewport_size=(width, height),
        )


__all__ = ["DesktopViewerState"]
