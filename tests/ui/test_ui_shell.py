"""Tests for the UI shell coordination layer."""

from __future__ import annotations

import tempfile
from pathlib import Path
import unittest

from src.core.app_state import AppState
from src.core.contracts import RenderViewOptions
from src.core.models import BasicPointCloud
from src.io import load_las_point_cloud, save_las_point_cloud
from src.platform.desktop import DesktopViewerState
from src.processing import ProcessingSettings
from src.scene import PointCloudRenderScene, build_render_scene
from src.ui import DesktopUiShell, UiShellSnapshot


class UiShellTests(unittest.TestCase):
    def test_ui_shell_loads_las_updates_app_state_and_renders_frame(self) -> None:
        point_cloud = BasicPointCloud(
            points=((1.0, 2.0, 3.0), (4.0, 5.0, 6.0)),
            attributes={
                "red": (1000, 2000),
                "green": (1100, 2100),
                "blue": (1200, 2200),
            },
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()

        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "ui-load.las"
            save_las_point_cloud(point_cloud, las_path)

            snapshot = shell.load_las_file(las_path)

        self.assertIsInstance(snapshot, UiShellSnapshot)
        self.assertEqual(snapshot.app_state.status, "ready")
        self.assertIsInstance(snapshot.app_state, AppState)
        self.assertTrue(snapshot.app_state.has_active_point_cloud)
        self.assertIsInstance(snapshot.app_state.active_render_scene, PointCloudRenderScene)
        self.assertEqual(snapshot.app_state.workflow_settings["loaded_path"], str(las_path))
        self.assertNotIn("last_save_path", snapshot.app_state.workflow_settings)
        self.assertIsNotNone(snapshot.current_frame)
        self.assertEqual(snapshot.current_frame.active_coloring_mode, "rgb")
        self.assertIsInstance(snapshot.viewer_state, DesktopViewerState)

    def test_ui_shell_accepts_prebuilt_scene_without_moving_truth_into_viewer_state(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 1.0), (0.0, 0.0, 2.0)),
            attributes={"intensity": (10, 30)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        render_scene = build_render_scene(point_cloud, scene_metadata={"scene_origin": "external"})
        shell = DesktopUiShell()

        snapshot = shell.set_active_render_scene(
            render_scene,
            point_cloud=point_cloud,
            workflow_settings_updates={"scene_origin": "external"},
        )

        self.assertIs(snapshot.app_state.active_point_cloud, point_cloud)
        self.assertIs(snapshot.app_state.active_render_scene, render_scene)
        self.assertEqual(snapshot.app_state.workflow_settings["scene_origin"], "external")
        self.assertIsNotNone(snapshot.current_frame)
        self.assertNotIn("active_point_cloud", snapshot.viewer_state.__slots__)
        self.assertNotIn("active_render_scene", snapshot.viewer_state.__slots__)

    def test_ui_shell_updates_viewer_state_without_mutating_app_truth(self) -> None:
        shell = DesktopUiShell()
        initial_app_state = shell.app_state

        snapshot = shell.set_focus_point(1.0, 2.0, 3.0)
        snapshot = shell.pan_view(10.0, -5.0)
        snapshot = shell.zoom_view(2.0)
        snapshot = shell.resize_viewport(1024, 768)

        self.assertEqual(snapshot.viewer_state.focus_point, (1.0, 2.0, 3.0))
        self.assertEqual(snapshot.viewer_state.pan_offset, (10.0, -5.0))
        self.assertEqual(snapshot.viewer_state.zoom, 2.0)
        self.assertEqual(snapshot.viewer_state.viewport_size, (1024, 768))
        self.assertIs(shell.app_state, initial_app_state)
        self.assertIsNone(snapshot.app_state.active_render_scene)

    def test_ui_shell_applies_view_options_without_mutating_scene_ownership(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 1.0), (0.0, 0.0, 2.0)),
            attributes={"intensity": (10, 30)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()
        shell.set_active_point_cloud(point_cloud)

        scene_before = shell.app_state.active_render_scene
        snapshot = shell.set_coloring_mode("intensity")
        snapshot = shell.set_point_size(3.5)
        snapshot = shell.set_toggle("show_bounds", True)

        self.assertIs(shell.app_state.active_render_scene, scene_before)
        self.assertEqual(
            snapshot.view_options,
            RenderViewOptions(
                coloring_mode="intensity",
                point_size=3.5,
                toggles={"show_bounds": True},
            ),
        )
        self.assertEqual(snapshot.current_frame.active_coloring_mode, "intensity")
        self.assertEqual(snapshot.current_frame.rendered_points[0].point_size, 3.5)
        self.assertIsNotNone(snapshot.current_frame.bounds_overlay)

    def test_ui_shell_saves_source_las_from_application_truth(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (1.0, 1.0, 1.0), (2.0, 2.0, 2.0), (3.0, 3.0, 3.0)),
            attributes={"intensity": (10, 20, 30, 40)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()
        shell.set_active_point_cloud(point_cloud)

        with _workspace_tempdir() as temp_dir:
            source_output_path = Path(temp_dir) / "ui-export-source-output.las"
            snapshot = shell.save_source_las(source_output_path)
            source_round_trip = load_las_point_cloud(source_output_path)

        self.assertEqual(source_round_trip.point_count, 4)
        self.assertEqual(snapshot.app_state.workflow_settings["last_save_target"], "source")
        self.assertEqual(snapshot.app_state.workflow_settings["last_save_path"], str(source_output_path))
        self.assertEqual(snapshot.app_state.workflow_settings["last_source_save_path"], str(source_output_path))

    def test_ui_shell_processes_source_truth_and_activates_display_scene(self) -> None:
        point_cloud = BasicPointCloud(
            points=(
                (0.0, 0.0, 0.0),
                (1.0, 0.0, 1.0),
                (2.0, 0.0, 2.0),
                (3.0, 0.0, 3.0),
                (4.0, 0.0, 4.0),
            ),
            attributes={"intensity": (10, 20, 30, 40, 50)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()
        shell.set_active_point_cloud(point_cloud)

        snapshot = shell.process_active_point_cloud(
            ProcessingSettings(display_decimation_step=2, export_decimation_step=3),
            scene_metadata={"integration_case": "ui-processing"},
        )

        self.assertIs(snapshot.app_state.active_point_cloud, point_cloud)
        self.assertIsNotNone(snapshot.processing_result)
        self.assertIsNotNone(snapshot.display_output)
        self.assertIsNotNone(snapshot.export_output)
        self.assertEqual(snapshot.display_output.retained_point_count, 3)
        self.assertEqual(snapshot.export_output.retained_point_count, 2)
        self.assertEqual(snapshot.app_state.workflow_settings["active_scene_source"], "processed_display_output")
        self.assertEqual(snapshot.app_state.workflow_settings["processing_settings"].display_decimation_step, 2)
        self.assertEqual(snapshot.app_state.active_render_scene.point_set.positions, snapshot.display_output.point_cloud.points)
        self.assertEqual(snapshot.app_state.active_render_scene.scene_metadata["integration_case"], "ui-processing")
        self.assertEqual(snapshot.viewer_state.viewport_size, (800, 600))
        self.assertIsNotNone(snapshot.current_frame)

    def test_ui_shell_saves_explicit_export_target_las(self) -> None:
        point_cloud = BasicPointCloud(
            points=(
                (0.0, 0.0, 0.0),
                (1.0, 0.0, 1.0),
                (2.0, 0.0, 2.0),
                (3.0, 0.0, 3.0),
                (4.0, 0.0, 4.0),
            ),
            attributes={"intensity": (10, 20, 30, 40, 50)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()
        shell.set_active_point_cloud(point_cloud)
        shell.process_active_point_cloud(ProcessingSettings(display_decimation_step=2, export_decimation_step=2))

        with _workspace_tempdir() as temp_dir:
            export_output_path = Path(temp_dir) / "ui-export-target-output.las"
            snapshot = shell.save_export_las(export_output_path)
            export_round_trip = load_las_point_cloud(export_output_path)

        self.assertEqual(export_round_trip.point_count, 3)
        self.assertEqual(snapshot.app_state.active_point_cloud.point_count, 5)
        self.assertEqual(snapshot.app_state.workflow_settings["last_save_target"], "export")
        self.assertEqual(snapshot.app_state.workflow_settings["last_save_path"], str(export_output_path))
        self.assertEqual(snapshot.app_state.workflow_settings["last_export_save_path"], str(export_output_path))

    def test_ui_shell_clears_stale_processing_references_when_source_changes(self) -> None:
        source_point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (1.0, 0.0, 1.0), (2.0, 0.0, 2.0)),
            attributes={"intensity": (10, 20, 30)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        replacement_point_cloud = BasicPointCloud(
            points=((10.0, 0.0, 10.0), (20.0, 0.0, 20.0)),
            attributes={"intensity": (100, 200)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()
        shell.set_active_point_cloud(source_point_cloud)
        shell.process_active_point_cloud(ProcessingSettings(display_decimation_step=2, export_decimation_step=2))

        snapshot = shell.set_active_point_cloud(replacement_point_cloud)

        self.assertIsNone(snapshot.processing_result)
        self.assertIsNone(snapshot.display_output)
        self.assertIsNone(snapshot.export_output)
        self.assertEqual(snapshot.app_state.workflow_settings["active_scene_source"], "source")

    def test_ui_shell_records_errors_in_neutral_app_error_slot(self) -> None:
        shell = DesktopUiShell()

        with self.assertRaises(FileNotFoundError):
            shell.load_las_file("D:\\CPV\\tests\\ui\\missing-file-does-not-exist.las")

        self.assertEqual(shell.app_state.status, "error")
        self.assertIsInstance(shell.app_state.error, FileNotFoundError)
        self.assertIsNone(shell.current_frame)

    def test_ui_shell_rejects_source_save_without_active_point_cloud(self) -> None:
        shell = DesktopUiShell()

        with _workspace_tempdir() as temp_dir:
            with self.assertRaisesRegex(ValueError, "no active point cloud"):
                shell.save_source_las(Path(temp_dir) / "ui-save-missing-output.las")

        self.assertEqual(shell.app_state.status, "error")
        self.assertIsInstance(shell.app_state.error, ValueError)

    def test_ui_shell_rejects_export_save_without_active_export_output(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (1.0, 0.0, 1.0)),
            attributes={"intensity": (10, 20)},
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()
        shell.set_active_point_cloud(point_cloud)

        with _workspace_tempdir() as temp_dir:
            with self.assertRaisesRegex(ValueError, "no active export-target"):
                shell.save_export_las(Path(temp_dir) / "ui-save-missing-export-output.las")

        self.assertEqual(shell.app_state.status, "error")
        self.assertIsInstance(shell.app_state.error, ValueError)


def _workspace_tempdir() -> tempfile.TemporaryDirectory[str]:
    return tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)


if __name__ == "__main__":
    unittest.main()
