"""Contract-freeze tests for shared core boundaries."""

from __future__ import annotations

import unittest
from dataclasses import fields, is_dataclass
from types import MappingProxyType
from typing import get_type_hints

from src.core.app_state import AppState
from src.core.contracts import ProcessingResult, RenderScene, RenderViewOptions, SceneBuilder
from src.core.models import BasicPointCloud, PointCloudBounds


class ContractFreezeTests(unittest.TestCase):
    def test_processing_result_fields_are_explicitly_split_by_target(self) -> None:
        self.assertTrue(is_dataclass(ProcessingResult))
        self.assertEqual(
            [field.name for field in fields(ProcessingResult)],
            ["display_output", "export_output", "diagnostics"],
        )

    def test_app_state_tracks_app_truth_without_viewer_state(self) -> None:
        self.assertTrue(is_dataclass(AppState))
        self.assertEqual(
            [field.name for field in fields(AppState)],
            [
                "active_point_cloud",
                "active_render_scene",
                "workflow_settings",
                "status",
                "error",
            ],
        )
        self.assertNotIn("viewer_state", [field.name for field in fields(AppState)])
        self.assertEqual(get_type_hints(AppState)["error"], object | None)

    def test_render_scene_contract_is_distinct_from_view_options_and_builder(self) -> None:
        self.assertTrue(is_dataclass(RenderViewOptions))
        self.assertIsNot(RenderViewOptions, RenderScene)
        self.assertIsNot(SceneBuilder, RenderScene)

    def test_basic_point_cloud_normalizes_source_data_and_bounds(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0, 1, 2), (3.5, 4, 5)),
            attributes={"intensity": (10, 20)},
            metadata={"source_path": "sample.las"},
        )

        self.assertEqual(point_cloud.point_count, 2)
        self.assertEqual(point_cloud.points[1], (3.5, 4.0, 5.0))
        self.assertEqual(point_cloud.attribute("intensity"), (10, 20))
        self.assertEqual(
            point_cloud.bounds,
            PointCloudBounds(min_x=0.0, min_y=1.0, min_z=2.0, max_x=3.5, max_y=4.0, max_z=5.0),
        )
        self.assertIsInstance(point_cloud.attributes, MappingProxyType)
        self.assertIsInstance(point_cloud.metadata, MappingProxyType)

    def test_basic_point_cloud_rejects_misaligned_attribute_lengths(self) -> None:
        with self.assertRaisesRegex(ValueError, "attribute column 'intensity'"):
            BasicPointCloud(points=((0, 0, 0),), attributes={"intensity": (1, 2)})

    def test_app_state_helpers_preserve_neutral_error_slot(self) -> None:
        initial = AppState(workflow_settings={"mode": "rgb"}, error={"message": "failed"})
        updated = initial.with_updates(status="processing")
        cleared = updated.cleared_error()

        self.assertEqual(initial.workflow_settings, {"mode": "rgb"})
        self.assertEqual(updated.status, "processing")
        self.assertEqual(updated.error, {"message": "failed"})
        self.assertIsNone(cleared.error)
        self.assertTrue(initial.has_active_point_cloud is False)


if __name__ == "__main__":
    unittest.main()
