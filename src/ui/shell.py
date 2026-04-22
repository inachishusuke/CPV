"""UI-shell orchestration without collapsing ownership boundaries."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Mapping

from src.core.app_state import AppState
from src.core.contracts import ProcessingResult, RenderViewOptions
from src.core.models import BasicPointCloud
from src.io import load_las_point_cloud, save_las_point_cloud
from src.platform.desktop import DesktopRenderFrame, DesktopRenderer, DesktopViewerState
from src.processing import DisplayPointCloudOutput, ExportPointCloudOutput, ProcessingSettings, process_point_cloud
from src.scene import (
    PointCloudRenderScene,
    build_render_scene,
    build_render_scene_from_processing_result,
)

_LOADED_PATH_KEY = "loaded_path"
_LAST_SAVE_PATH_KEY = "last_save_path"
_LAST_SAVE_TARGET_KEY = "last_save_target"
_LAST_SOURCE_SAVE_PATH_KEY = "last_source_save_path"
_LAST_EXPORT_SAVE_PATH_KEY = "last_export_save_path"
_ACTIVE_SCENE_SOURCE_KEY = "active_scene_source"
_PROCESSING_SETTINGS_KEY = "processing_settings"
_PROCESSING_RESULT_KEY = "processing_result"
_PROCESSING_DISPLAY_OUTPUT_KEY = "processing_display_output"
_PROCESSING_EXPORT_OUTPUT_KEY = "processing_export_output"


@dataclass(frozen=True, slots=True)
class UiShellSnapshot:
    """Serializable UI-shell view of app, viewer, and frame state."""

    app_state: AppState
    viewer_state: DesktopViewerState
    view_options: RenderViewOptions
    current_frame: DesktopRenderFrame | None = None
    processing_result: ProcessingResult | None = None
    display_output: DisplayPointCloudOutput | None = None
    export_output: ExportPointCloudOutput | None = None

    @property
    def can_render(self) -> bool:
        """Report whether a renderable scene is currently active."""

        return self.app_state.active_render_scene is not None


@dataclass(slots=True)
class DesktopUiShell:
    """Coordinate app state, desktop view state, and renderer invocation."""

    renderer: DesktopRenderer = field(default_factory=DesktopRenderer)
    app_state: AppState = field(default_factory=AppState)
    viewer_state: DesktopViewerState = field(default_factory=DesktopViewerState)
    view_options: RenderViewOptions = field(default_factory=RenderViewOptions)
    current_frame: DesktopRenderFrame | None = None

    def load_las_file(self, path: str | Path) -> UiShellSnapshot:
        """Load source data, build scene content, and refresh the desktop frame."""

        source_path = Path(path)
        self.app_state = self.app_state.with_updates(status="loading", error=None)
        try:
            point_cloud = load_las_point_cloud(source_path)
            workflow_updates = self._workflow_updates(
                active_scene_source="source",
                workflow_settings_updates={
                    _LOADED_PATH_KEY: str(source_path),
                    _LAST_SAVE_PATH_KEY: None,
                    _LAST_SAVE_TARGET_KEY: None,
                    _LAST_SOURCE_SAVE_PATH_KEY: None,
                    _LAST_EXPORT_SAVE_PATH_KEY: None,
                },
            )
            return self.set_active_point_cloud(
                point_cloud,
                workflow_settings_updates=workflow_updates,
            )
        except Exception as exc:
            self.current_frame = None
            self.app_state = self.app_state.with_updates(status="error", error=exc)
            raise

    def set_active_point_cloud(
        self,
        point_cloud: BasicPointCloud,
        *,
        scene_metadata: Mapping[str, object] | None = None,
        workflow_settings_updates: Mapping[str, object | None] | None = None,
    ) -> UiShellSnapshot:
        """Build a render scene from canonical source data and activate it."""

        render_scene = build_render_scene(point_cloud, scene_metadata=scene_metadata)
        return self._commit_render_state(
            active_render_scene=render_scene,
            active_point_cloud=point_cloud,
            workflow_settings_updates=self._workflow_updates(
                active_scene_source="source",
                workflow_settings_updates=workflow_settings_updates,
            ),
        )

    def set_active_render_scene(
        self,
        render_scene: PointCloudRenderScene,
        *,
        point_cloud: BasicPointCloud | None = None,
        workflow_settings_updates: Mapping[str, object | None] | None = None,
    ) -> UiShellSnapshot:
        """Apply canonical render-scene content prepared by upstream layers."""

        return self._commit_render_state(
            active_render_scene=render_scene,
            active_point_cloud=point_cloud,
            workflow_settings_updates=self._workflow_updates(
                active_scene_source="external_render_scene",
                workflow_settings_updates=workflow_settings_updates,
            ),
        )

    def process_active_point_cloud(
        self,
        settings: ProcessingSettings | None = None,
        *,
        scene_metadata: Mapping[str, object] | None = None,
    ) -> UiShellSnapshot:
        """Process the canonical source point cloud and activate the display-target scene."""

        source_point_cloud = self._require_active_point_cloud()
        effective_settings = settings or ProcessingSettings()
        self.app_state = self.app_state.with_updates(status="processing", error=None)
        try:
            processing_result = process_point_cloud(source_point_cloud, settings=effective_settings)
            return self.set_processing_result(
                processing_result,
                scene_metadata=scene_metadata,
                processing_settings=effective_settings,
            )
        except Exception as exc:
            self.app_state = self.app_state.with_updates(status="error", error=exc)
            raise

    def set_processing_result(
        self,
        processing_result: ProcessingResult,
        *,
        scene_metadata: Mapping[str, object] | None = None,
        processing_settings: ProcessingSettings | None = None,
    ) -> UiShellSnapshot:
        """Activate an upstream processing result without moving processing into the UI layer."""

        active_point_cloud = self._require_active_point_cloud()
        display_output = self._require_display_output(processing_result)
        export_output = self._require_export_output(processing_result)
        render_scene = build_render_scene_from_processing_result(
            processing_result,
            scene_metadata=scene_metadata,
        )
        workflow_updates = self._workflow_updates(
            active_scene_source="processed_display_output",
            workflow_settings_updates={
                _PROCESSING_RESULT_KEY: processing_result,
                _PROCESSING_DISPLAY_OUTPUT_KEY: display_output,
                _PROCESSING_EXPORT_OUTPUT_KEY: export_output,
                _PROCESSING_SETTINGS_KEY: processing_settings,
            },
        )
        return self._commit_render_state(
            active_render_scene=render_scene,
            active_point_cloud=active_point_cloud,
            workflow_settings_updates=workflow_updates,
        )

    def save_source_las(self, path: str | Path) -> UiShellSnapshot:
        """Save the canonical source point cloud without reinterpreting targets."""

        source_path = Path(path)
        self.app_state = self.app_state.with_updates(status="saving", error=None)
        try:
            point_cloud = self._require_active_point_cloud()
            save_las_point_cloud(point_cloud, source_path)
            workflow_updates = {
                _LAST_SAVE_PATH_KEY: str(source_path),
                _LAST_SAVE_TARGET_KEY: "source",
                _LAST_SOURCE_SAVE_PATH_KEY: str(source_path),
            }
            workflow_settings = self._merged_workflow_settings(workflow_updates)
            self.app_state = self.app_state.with_updates(
                workflow_settings=workflow_settings,
                status="ready",
                error=None,
            )
        except Exception as exc:
            self.app_state = self.app_state.with_updates(status="error", error=exc)
            raise
        return self.snapshot()

    def save_export_las(self, path: str | Path) -> UiShellSnapshot:
        """Save the explicit export-target processing output without blurring source truth."""

        export_path = Path(path)
        self.app_state = self.app_state.with_updates(status="saving", error=None)
        try:
            export_point_cloud = self._require_export_point_cloud()
            save_las_point_cloud(export_point_cloud, export_path)
            workflow_updates = {
                _LAST_SAVE_PATH_KEY: str(export_path),
                _LAST_SAVE_TARGET_KEY: "export",
                _LAST_EXPORT_SAVE_PATH_KEY: str(export_path),
            }
            workflow_settings = self._merged_workflow_settings(workflow_updates)
            self.app_state = self.app_state.with_updates(
                workflow_settings=workflow_settings,
                status="ready",
                error=None,
            )
        except Exception as exc:
            self.app_state = self.app_state.with_updates(status="error", error=exc)
            raise
        return self.snapshot()

    def set_coloring_mode(self, coloring_mode: str) -> UiShellSnapshot:
        """Adjust view configuration without changing scene ownership."""

        self.view_options = replace(self.view_options, coloring_mode=coloring_mode)
        return self._rerender_if_possible()

    def set_point_size(self, point_size: float) -> UiShellSnapshot:
        """Adjust desktop point size in view options."""

        self.view_options = replace(self.view_options, point_size=float(point_size))
        return self._rerender_if_possible()

    def set_toggle(self, toggle_name: str, enabled: bool) -> UiShellSnapshot:
        """Adjust a desktop view toggle without mutating the active scene."""

        toggles = dict(self.view_options.toggles)
        toggles[toggle_name] = bool(enabled)
        self.view_options = replace(self.view_options, toggles=toggles)
        return self._rerender_if_possible()

    def set_focus_point(self, x: float, y: float, z: float) -> UiShellSnapshot:
        """Update the transient desktop focus point."""

        self.viewer_state = DesktopViewerState(
            focus_point=(x, y, z),
            pan_offset=self.viewer_state.pan_offset,
            zoom=self.viewer_state.zoom,
            viewport_size=self.viewer_state.viewport_size,
        )
        return self._rerender_if_possible()

    def pan_view(self, dx: float, dy: float) -> UiShellSnapshot:
        """Update transient viewer state for desktop panning."""

        self.viewer_state = self.viewer_state.with_pan(dx, dy)
        return self._rerender_if_possible()

    def zoom_view(self, zoom: float) -> UiShellSnapshot:
        """Update transient viewer zoom state."""

        self.viewer_state = self.viewer_state.with_zoom(zoom)
        return self._rerender_if_possible()

    def resize_viewport(self, width: int, height: int) -> UiShellSnapshot:
        """Update transient viewport dimensions and refresh the frame."""

        self.viewer_state = self.viewer_state.with_viewport(width, height)
        return self._rerender_if_possible()

    def snapshot(self) -> UiShellSnapshot:
        """Expose a stable view-model snapshot for UI composition."""

        return UiShellSnapshot(
            app_state=self.app_state,
            viewer_state=self.viewer_state,
            view_options=self.view_options,
            current_frame=self.current_frame,
            processing_result=self._workflow_value(_PROCESSING_RESULT_KEY, ProcessingResult),
            display_output=self._workflow_value(_PROCESSING_DISPLAY_OUTPUT_KEY, DisplayPointCloudOutput),
            export_output=self._workflow_value(_PROCESSING_EXPORT_OUTPUT_KEY, ExportPointCloudOutput),
        )

    def _rerender_if_possible(self) -> UiShellSnapshot:
        render_scene = self.app_state.active_render_scene
        if render_scene is not None:
            self.current_frame = self.renderer.render(
                self._require_render_scene(render_scene),
                self.view_options,
                self.viewer_state,
            )
        return self.snapshot()

    def _commit_render_state(
        self,
        *,
        active_render_scene: PointCloudRenderScene,
        active_point_cloud: BasicPointCloud | None,
        workflow_settings_updates: Mapping[str, object | None] | None,
    ) -> UiShellSnapshot:
        next_app_state = self.app_state.with_updates(
            active_point_cloud=active_point_cloud or self.app_state.active_point_cloud,
            active_render_scene=active_render_scene,
            workflow_settings=self._merged_workflow_settings(workflow_settings_updates),
            status="ready",
            error=None,
        )
        next_frame = self.renderer.render(active_render_scene, self.view_options, self.viewer_state)
        self.app_state = next_app_state
        self.current_frame = next_frame
        return self.snapshot()

    def _merged_workflow_settings(
        self,
        workflow_settings_updates: Mapping[str, object | None] | None,
    ) -> dict[str, object]:
        workflow_settings = dict(self.app_state.workflow_settings)
        if workflow_settings_updates is None:
            return workflow_settings

        for key, value in workflow_settings_updates.items():
            if value is None:
                workflow_settings.pop(key, None)
            else:
                workflow_settings[key] = value
        return workflow_settings

    @staticmethod
    def _workflow_updates(
        *,
        active_scene_source: str,
        workflow_settings_updates: Mapping[str, object | None] | None = None,
    ) -> dict[str, object | None]:
        updates: dict[str, object | None] = {
            _ACTIVE_SCENE_SOURCE_KEY: active_scene_source,
            _PROCESSING_RESULT_KEY: None,
            _PROCESSING_DISPLAY_OUTPUT_KEY: None,
            _PROCESSING_EXPORT_OUTPUT_KEY: None,
            _PROCESSING_SETTINGS_KEY: None,
        }
        if workflow_settings_updates is not None:
            updates.update(workflow_settings_updates)
        return updates

    def _workflow_value(self, key: str, expected_type: type[object]) -> object | None:
        value = self.app_state.workflow_settings.get(key)
        if isinstance(value, expected_type):
            return value
        return None

    def _require_active_point_cloud(self) -> BasicPointCloud:
        point_cloud = self.app_state.active_point_cloud
        if not isinstance(point_cloud, BasicPointCloud):
            raise ValueError("no active point cloud is available in application state")
        return point_cloud

    @staticmethod
    def _require_display_output(processing_result: ProcessingResult) -> DisplayPointCloudOutput:
        display_output = processing_result.display_output
        if not isinstance(display_output, DisplayPointCloudOutput):
            raise ValueError("processing_result.display_output must be a DisplayPointCloudOutput")
        if display_output.point_cloud.metadata.get("processing_target") not in (None, "display"):
            raise ValueError("processing_result.display_output must reference a display-target point cloud")
        return display_output

    @staticmethod
    def _require_export_output(processing_result: ProcessingResult) -> ExportPointCloudOutput:
        export_output = processing_result.export_output
        if not isinstance(export_output, ExportPointCloudOutput):
            raise ValueError("processing_result.export_output must be an ExportPointCloudOutput")
        if export_output.point_cloud.metadata.get("processing_target") not in (None, "export"):
            raise ValueError("processing_result.export_output must reference an export-target point cloud")
        return export_output

    def _require_export_point_cloud(self) -> BasicPointCloud:
        export_output = self._workflow_value(_PROCESSING_EXPORT_OUTPUT_KEY, ExportPointCloudOutput)
        if not isinstance(export_output, ExportPointCloudOutput):
            raise ValueError("no active export-target processing output is available in application state")
        export_point_cloud = export_output.point_cloud
        if not isinstance(export_point_cloud, BasicPointCloud):
            raise ValueError("processing export output must expose BasicPointCloud for LAS save")
        if export_point_cloud.metadata.get("processing_target") not in (None, "export"):
            raise ValueError("processing export output must preserve explicit export-target metadata")
        return export_point_cloud

    @staticmethod
    def _require_render_scene(render_scene: object) -> PointCloudRenderScene:
        if not isinstance(render_scene, PointCloudRenderScene):
            raise ValueError("active_render_scene must be a PointCloudRenderScene for desktop rendering")
        return render_scene


__all__ = ["DesktopUiShell", "UiShellSnapshot"]
