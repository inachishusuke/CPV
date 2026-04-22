"""Desktop rendering behavior for scene-layer point-cloud content."""

from __future__ import annotations

from dataclasses import dataclass

from src.core.contracts import RenderViewOptions
from src.scene import PointCloudRenderScene
from src.platform.desktop.viewer_state import DesktopViewerState

RgbColor = tuple[int, int, int]
ScreenPoint = tuple[float, float]


@dataclass(frozen=True, slots=True)
class RenderedPoint:
    """A desktop-renderable point after view and camera application."""

    screen_position: ScreenPoint
    depth: float
    color: RgbColor
    point_size: float


@dataclass(frozen=True, slots=True)
class ScreenSpaceBoundsOverlay:
    """Optional screen-space bounds overlay for the current scene."""

    top_left: ScreenPoint
    bottom_right: ScreenPoint


@dataclass(frozen=True, slots=True)
class DesktopRenderFrame:
    """Renderer output ready for a desktop display surface."""

    viewport_size: tuple[int, int]
    active_coloring_mode: str
    rendered_points: tuple[RenderedPoint, ...]
    bounds_overlay: ScreenSpaceBoundsOverlay | None = None

    @property
    def point_count(self) -> int:
        """Return the number of rendered points in this frame."""

        return len(self.rendered_points)


@dataclass(frozen=True, slots=True)
class DesktopRenderer:
    """Consume canonical scene content for standard desktop rendering."""

    def render(
        self,
        scene: PointCloudRenderScene,
        view_options: RenderViewOptions,
        viewer_state: DesktopViewerState,
    ) -> DesktopRenderFrame:
        active_coloring_mode = self._resolve_coloring_mode(scene, view_options)
        colors = self._resolve_colors(scene, active_coloring_mode)
        point_size = max(0.1, float(view_options.point_size))

        rendered_points = tuple(
            RenderedPoint(
                screen_position=self._project_position(position, viewer_state),
                depth=float(position[2] - viewer_state.focus_point[2]),
                color=color,
                point_size=point_size,
            )
            for position, color in zip(scene.point_set.positions, colors, strict=True)
        )
        bounds_overlay = self._resolve_bounds_overlay(scene, view_options, viewer_state)

        return DesktopRenderFrame(
            viewport_size=viewer_state.viewport_size,
            active_coloring_mode=active_coloring_mode,
            rendered_points=rendered_points,
            bounds_overlay=bounds_overlay,
        )

    @staticmethod
    def _resolve_coloring_mode(scene: PointCloudRenderScene, view_options: RenderViewOptions) -> str:
        if view_options.coloring_mode in scene.available_coloring_modes:
            return view_options.coloring_mode
        if scene.available_coloring_modes:
            return scene.available_coloring_modes[0]
        raise ValueError("scene does not expose any coloring modes for desktop rendering")

    def _resolve_colors(
        self,
        scene: PointCloudRenderScene,
        active_coloring_mode: str,
    ) -> tuple[RgbColor, ...]:
        if active_coloring_mode == "rgb":
            rgb_values = scene.point_set.rgb_values
            if rgb_values is None:
                raise ValueError("rgb coloring requested but scene does not expose rgb values")
            return tuple(self._to_display_rgb(rgb) for rgb in rgb_values)

        if active_coloring_mode == "intensity":
            intensity_values = scene.point_set.intensity_values
            if intensity_values is None:
                raise ValueError("intensity coloring requested but scene does not expose intensity values")
            grayscale = self._normalize_values(intensity_values)
            return tuple((value, value, value) for value in grayscale)

        if active_coloring_mode == "z":
            normalized_z = self._normalize_values(scene.point_set.z_values)
            return tuple((value, 64, 255 - value) for value in normalized_z)

        raise ValueError(f"unsupported coloring mode '{active_coloring_mode}'")

    @staticmethod
    def _normalize_values(values: tuple[float, ...]) -> tuple[int, ...]:
        if not values:
            return ()
        minimum = min(values)
        maximum = max(values)
        if minimum == maximum:
            return tuple(255 for _ in values)
        return tuple(
            int(round(((value - minimum) / (maximum - minimum)) * 255.0))
            for value in values
        )

    @staticmethod
    def _to_display_rgb(rgb: tuple[int, int, int]) -> RgbColor:
        return tuple(DesktopRenderer._to_display_component(component) for component in rgb)

    @staticmethod
    def _to_display_component(component: int) -> int:
        value = int(component)
        if value <= 255:
            return max(0, value)
        return max(0, min(255, int(round(value / 257.0))))

    @staticmethod
    def _project_position(
        position: tuple[float, float, float],
        viewer_state: DesktopViewerState,
    ) -> ScreenPoint:
        viewport_width, viewport_height = viewer_state.viewport_size
        x = ((position[0] - viewer_state.focus_point[0]) + viewer_state.pan_offset[0]) * viewer_state.zoom
        y = ((position[1] - viewer_state.focus_point[1]) + viewer_state.pan_offset[1]) * viewer_state.zoom
        screen_x = (viewport_width / 2.0) + x
        screen_y = (viewport_height / 2.0) - y
        return (screen_x, screen_y)

    def _resolve_bounds_overlay(
        self,
        scene: PointCloudRenderScene,
        view_options: RenderViewOptions,
        viewer_state: DesktopViewerState,
    ) -> ScreenSpaceBoundsOverlay | None:
        if not bool(view_options.toggles.get("show_bounds", False)):
            return None
        if scene.bounds is None:
            return None

        top_left = self._project_position(
            (scene.bounds.min_x, scene.bounds.max_y, scene.bounds.min_z),
            viewer_state,
        )
        bottom_right = self._project_position(
            (scene.bounds.max_x, scene.bounds.min_y, scene.bounds.max_z),
            viewer_state,
        )
        return ScreenSpaceBoundsOverlay(top_left=top_left, bottom_right=bottom_right)


__all__ = [
    "DesktopRenderFrame",
    "DesktopRenderer",
    "RenderedPoint",
    "ScreenSpaceBoundsOverlay",
]
