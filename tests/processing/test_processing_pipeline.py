"""Tests for processing target separation and immutable source handling."""

from __future__ import annotations

import unittest

from src.core.contracts import ProcessingResult
from src.core.models import BasicPointCloud
from src.processing import (
    AxisAlignedRoi,
    DisplayPointCloudOutput,
    ExportPointCloudOutput,
    PointCloudProcessor,
    ProcessingSettings,
    process_point_cloud,
)
from src.scene import PointCloudRenderScene


class ProcessingPipelineTests(unittest.TestCase):
    def test_display_and_export_outputs_remain_distinct_even_with_matching_settings(self) -> None:
        source = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
            attributes={"intensity": (10, 20)},
        )

        result = process_point_cloud(source, ProcessingSettings())

        self.assertIsNot(result.display_output, result.export_output)
        self.assertIsNot(result.display_output.point_cloud, result.export_output.point_cloud)
        self.assertEqual(result.display_output.point_cloud.points, result.export_output.point_cloud.points)
        self.assertEqual(result.display_output.point_cloud.metadata["processing_target"], "display")
        self.assertEqual(result.export_output.point_cloud.metadata["processing_target"], "export")

    def test_process_point_cloud_splits_display_and_export_targets(self) -> None:
        source = BasicPointCloud(
            points=(
                (0.0, 0.0, 0.0),
                (1.0, 0.0, 0.0),
                (2.0, 0.0, 0.0),
                (3.0, 0.0, 0.0),
                (4.0, 0.0, 0.0),
            ),
            attributes={"intensity": (10, 20, 30, 40, 50)},
        )
        settings = ProcessingSettings(
            display_decimation_step=2,
            export_decimation_step=3,
        )

        result = process_point_cloud(source, settings)

        self.assertIsInstance(result, ProcessingResult)
        self.assertIsInstance(result.display_output, DisplayPointCloudOutput)
        self.assertIsInstance(result.export_output, ExportPointCloudOutput)
        self.assertEqual(result.display_output.point_cloud.points, ((0.0, 0.0, 0.0), (2.0, 0.0, 0.0), (4.0, 0.0, 0.0)))
        self.assertEqual(result.export_output.point_cloud.points, ((0.0, 0.0, 0.0), (3.0, 0.0, 0.0)))
        self.assertEqual(result.display_output.point_cloud.metadata["processing_target"], "display")
        self.assertEqual(result.export_output.point_cloud.metadata["processing_target"], "export")

    def test_process_point_cloud_applies_roi_without_mutating_canonical_source(self) -> None:
        source = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (5.0, 5.0, 5.0), (10.0, 10.0, 10.0)),
            attributes={"classification": (1, 2, 3)},
        )
        original_points = source.points
        original_attributes = source.attributes["classification"]
        settings = ProcessingSettings(
            display_decimation_step=1,
            export_decimation_step=1,
            roi=AxisAlignedRoi(min_x=0.0, min_y=0.0, min_z=0.0, max_x=6.0, max_y=6.0, max_z=6.0),
        )

        result = PointCloudProcessor().process(source, settings)

        self.assertEqual(source.points, original_points)
        self.assertEqual(source.attributes["classification"], original_attributes)
        self.assertEqual(result.display_output.point_cloud.points, ((0.0, 0.0, 0.0), (5.0, 5.0, 5.0)))
        self.assertEqual(result.export_output.point_cloud.points, ((0.0, 0.0, 0.0), (5.0, 5.0, 5.0)))
        self.assertTrue(result.display_output.roi_applied)
        self.assertTrue(result.export_output.roi_applied)

    def test_process_point_cloud_does_not_mutate_source_metadata_in_place(self) -> None:
        source = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (1.0, 1.0, 1.0), (2.0, 2.0, 2.0)),
            metadata={"dataset_name": "sample"},
        )

        result = process_point_cloud(
            source,
            ProcessingSettings(display_decimation_step=2, export_decimation_step=1),
        )

        self.assertEqual(dict(source.metadata), {"dataset_name": "sample"})
        self.assertNotIn("processing_target", source.metadata)
        self.assertEqual(result.display_output.point_cloud.metadata["dataset_name"], "sample")
        self.assertEqual(result.export_output.point_cloud.metadata["dataset_name"], "sample")
        self.assertEqual(result.display_output.point_cloud.metadata["processing_target"], "display")
        self.assertEqual(result.export_output.point_cloud.metadata["processing_target"], "export")

    def test_processing_output_remains_source_oriented_and_not_render_scene(self) -> None:
        source = BasicPointCloud(points=((1.0, 2.0, 3.0),))

        result = process_point_cloud(source)

        self.assertIsInstance(result.display_output.point_cloud, BasicPointCloud)
        self.assertIsInstance(result.export_output.point_cloud, BasicPointCloud)
        self.assertNotIsInstance(result.display_output, PointCloudRenderScene)
        self.assertNotIsInstance(result.export_output, PointCloudRenderScene)
        self.assertNotIn("render_scene", result.diagnostics.metadata)

    def test_processing_settings_validate_decimation_steps(self) -> None:
        with self.assertRaisesRegex(ValueError, "display_decimation_step"):
            ProcessingSettings(display_decimation_step=0)
        with self.assertRaisesRegex(ValueError, "export_decimation_step"):
            ProcessingSettings(export_decimation_step=0)


if __name__ == "__main__":
    unittest.main()
