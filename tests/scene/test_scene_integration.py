"""Tests for scene integration with processing display outputs."""

from __future__ import annotations

import unittest
from dataclasses import dataclass, fields

from src.core.contracts import ProcessingDiagnostics, ProcessingResult, RenderViewOptions, SceneBuilder
from src.core.models import BasicPointCloud
from src.scene import (
    PointCloudRenderScene,
    PointCloudSceneBuilder,
    build_render_scene_from_display_output,
    build_render_scene_from_processing_result,
)


@dataclass(frozen=True, slots=True)
class StubDisplayPointCloudOutput:
    point_cloud: BasicPointCloud
    source_point_count: int
    retained_point_count: int
    decimation_step: int
    roi_applied: bool


class SceneIntegrationTests(unittest.TestCase):
    def test_scene_integration_builds_scene_from_display_output_only(self) -> None:
        display_point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0), (2.0, 2.0, 2.0)),
            attributes={"intensity": (10, 30)},
        )
        display_output = StubDisplayPointCloudOutput(
            point_cloud=display_point_cloud,
            source_point_count=3,
            retained_point_count=2,
            decimation_step=2,
            roi_applied=False,
        )

        scene = build_render_scene_from_display_output(display_output)

        self.assertIsInstance(scene, PointCloudRenderScene)
        self.assertEqual(scene.point_set.positions, ((0.0, 0.0, 0.0), (2.0, 2.0, 2.0)))
        self.assertEqual(scene.available_coloring_modes, ("intensity", "z"))
        self.assertEqual(scene.scene_metadata["integration_source"], "display_output")
        self.assertEqual(scene.scene_metadata["display_target_decimation_step"], 2)
        self.assertNotIn("export_target_decimation_step", scene.scene_metadata)

    def test_scene_integration_accepts_processing_result_with_explicit_target_awareness(self) -> None:
        display_point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 5.0), (10.0, 10.0, 15.0)),
            attributes={"red": (100, 200), "green": (110, 210), "blue": (120, 220)},
        )
        display_output = StubDisplayPointCloudOutput(
            point_cloud=display_point_cloud,
            source_point_count=2,
            retained_point_count=2,
            decimation_step=1,
            roi_applied=False,
        )
        processing_result = ProcessingResult(
            display_output=display_output,
            diagnostics=ProcessingDiagnostics(
                messages=("display pipeline retained all points",),
                metadata={"display_retained_point_count": 2},
            ),
        )

        scene = build_render_scene_from_processing_result(
            processing_result,
            scene_metadata={"scene_name": "processed-display"},
        )

        self.assertEqual(scene.scene_metadata["integration_source"], "display_output")
        self.assertEqual(scene.scene_metadata["scene_name"], "processed-display")
        self.assertEqual(scene.scene_metadata["processing_messages"], processing_result.diagnostics.messages)
        self.assertEqual(
            scene.scene_metadata["processing_metadata"]["display_retained_point_count"],
            processing_result.display_output.retained_point_count,
        )

    def test_scene_builder_remains_scene_owned_during_integration(self) -> None:
        builder = PointCloudSceneBuilder()
        self.assertIsInstance(builder, SceneBuilder)
        self.assertNotIn("view_options", [field.name for field in fields(PointCloudRenderScene)])
        self.assertNotIn("renderer", [field.name for field in fields(PointCloudRenderScene)])
        self.assertNotIn("ui_state", [field.name for field in fields(PointCloudRenderScene)])
        self.assertIsNot(PointCloudRenderScene, RenderViewOptions)

    def test_scene_integration_rejects_non_display_outputs(self) -> None:
        invalid_result = ProcessingResult(
            display_output=object(),
            diagnostics=ProcessingDiagnostics(),
        )

        with self.assertRaisesRegex(ValueError, "BasicPointCloud"):
            build_render_scene_from_processing_result(invalid_result)

    def test_scene_integration_rejects_export_target_point_clouds(self) -> None:
        export_point_cloud = BasicPointCloud(
            points=((1.0, 1.0, 1.0),),
            metadata={"processing_target": "export"},
        )
        export_shaped_output = StubDisplayPointCloudOutput(
            point_cloud=export_point_cloud,
            source_point_count=1,
            retained_point_count=1,
            decimation_step=1,
            roi_applied=False,
        )

        with self.assertRaisesRegex(ValueError, "display-target"):
            build_render_scene_from_display_output(export_shaped_output)


if __name__ == "__main__":
    unittest.main()
