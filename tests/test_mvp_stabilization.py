"""End-to-end stabilization coverage for the MVP workflow."""

from __future__ import annotations

import tempfile
from pathlib import Path
import unittest

from src.core.models import BasicPointCloud
from src.io import load_las_point_cloud, save_las_point_cloud
from src.processing import AxisAlignedRoi, ProcessingSettings
from src.ui import DesktopUiShell


class MvpStabilizationTests(unittest.TestCase):
    def test_end_to_end_las_process_render_and_export_flow(self) -> None:
        source_point_cloud = BasicPointCloud(
            points=(
                (0.0, 0.0, 0.0),
                (1.0, 1.0, 1.0),
                (2.0, 2.0, 2.0),
                (3.0, 3.0, 3.0),
                (4.0, 4.0, 4.0),
                (5.0, 5.0, 5.0),
            ),
            attributes={
                "intensity": (10, 20, 30, 40, 50, 60),
                "red": (100, 200, 300, 400, 500, 600),
                "green": (110, 210, 310, 410, 510, 610),
                "blue": (120, 220, 320, 420, 520, 620),
            },
            metadata={"las_scale": (0.001, 0.001, 0.001)},
        )
        shell = DesktopUiShell()

        with _workspace_tempdir() as temp_dir:
            input_path = Path(temp_dir) / "stabilization-input.las"
            export_path = Path(temp_dir) / "stabilization-export.las"
            save_las_point_cloud(source_point_cloud, input_path)

            load_snapshot = shell.load_las_file(input_path)
            processed_snapshot = shell.process_active_point_cloud(
                ProcessingSettings(
                    display_decimation_step=2,
                    export_decimation_step=3,
                    roi=AxisAlignedRoi(
                        min_x=1.0,
                        min_y=1.0,
                        min_z=1.0,
                        max_x=4.0,
                        max_y=4.0,
                        max_z=4.0,
                    ),
                )
            )
            export_snapshot = shell.save_export_las(export_path)
            exported_point_cloud = load_las_point_cloud(export_path)

        self.assertEqual(load_snapshot.app_state.active_point_cloud.point_count, 6)
        self.assertEqual(processed_snapshot.app_state.active_render_scene.point_count, 2)
        self.assertEqual(processed_snapshot.current_frame.point_count, 2)
        self.assertEqual(processed_snapshot.export_output.retained_point_count, 2)
        self.assertEqual(exported_point_cloud.point_count, 2)
        self.assertEqual(export_snapshot.app_state.workflow_settings["last_save_target"], "export")
        self.assertIsNone(export_snapshot.app_state.error)


def _workspace_tempdir() -> tempfile.TemporaryDirectory[str]:
    return tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)


if __name__ == "__main__":
    unittest.main()
