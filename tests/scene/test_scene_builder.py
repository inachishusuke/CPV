"""Tests for scene-layer construction and ownership boundaries."""

from __future__ import annotations

import unittest
from dataclasses import fields, is_dataclass
from types import MappingProxyType

from src.core.contracts import RenderScene, RenderViewOptions, SceneBuilder
from src.core.models import BasicPointCloud, PointCloudBounds
from src.scene import PointCloudRenderScene, PointCloudSceneBuilder, ScenePointSet, build_render_scene


class SceneBuilderTests(unittest.TestCase):
    def test_point_cloud_scene_builder_builds_render_scene_from_basic_point_cloud(self) -> None:
        point_cloud = BasicPointCloud(
            points=((1.0, 2.0, 3.0), (4.0, 5.0, 6.0)),
            attributes={
                "intensity": (12, 24),
                "red": (100, 200),
                "green": (110, 210),
                "blue": (120, 220),
            },
            metadata={"source_path": "sample.las", "las_point_format": 3},
        )

        scene = build_render_scene(point_cloud, scene_metadata={"scene_name": "main"})

        self.assertIsInstance(scene, PointCloudRenderScene)
        self.assertIsInstance(scene, RenderScene)
        self.assertEqual(scene.point_count, 2)
        self.assertEqual(scene.point_set.positions, point_cloud.points)
        self.assertEqual(scene.point_set.z_values, (3.0, 6.0))
        self.assertEqual(scene.point_set.intensity_values, (12.0, 24.0))
        self.assertEqual(scene.point_set.rgb_values, ((100, 110, 120), (200, 210, 220)))
        self.assertEqual(scene.available_coloring_modes, ("rgb", "intensity", "z"))
        self.assertEqual(scene.bounds, PointCloudBounds(1.0, 2.0, 3.0, 4.0, 5.0, 6.0))
        self.assertEqual(scene.source_metadata["source_path"], "sample.las")
        self.assertEqual(scene.scene_metadata["scene_name"], "main")
        self.assertEqual(scene.scene_metadata["scene_kind"], "point_cloud")

    def test_scene_builder_stays_in_scene_layer_and_view_options_stay_separate(self) -> None:
        self.assertTrue(is_dataclass(PointCloudSceneBuilder))
        self.assertTrue(is_dataclass(PointCloudRenderScene))
        self.assertTrue(is_dataclass(ScenePointSet))
        self.assertIsInstance(PointCloudSceneBuilder(), SceneBuilder)
        self.assertTrue(is_dataclass(RenderViewOptions))
        self.assertNotIn("view_options", [field.name for field in fields(PointCloudRenderScene)])
        self.assertNotIn("coloring_mode", [field.name for field in fields(PointCloudRenderScene)])
        self.assertNotIn("point_size", [field.name for field in fields(PointCloudRenderScene)])
        self.assertIsNot(PointCloudRenderScene, RenderViewOptions)

    def test_scene_does_not_keep_source_object_as_canonical_scene_content(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 1.0, 2.0),),
            metadata={"source_path": "kept-in-metadata-only.las"},
        )

        scene = PointCloudSceneBuilder().build(point_cloud)

        self.assertEqual(
            [field.name for field in fields(PointCloudRenderScene)],
            ["point_set", "bounds", "available_coloring_modes", "source_metadata", "scene_metadata"],
        )
        self.assertEqual(scene.point_set.positions, ((0.0, 1.0, 2.0),))
        self.assertIsInstance(scene.source_metadata, MappingProxyType)
        self.assertNotIn("point_cloud", [field.name for field in fields(PointCloudRenderScene)])
        self.assertNotIn("viewer_state", [field.name for field in fields(PointCloudRenderScene)])

    def test_scene_builder_ignores_incomplete_rgb_columns_and_keeps_z_available(self) -> None:
        point_cloud = BasicPointCloud(
            points=((10.0, 11.0, 12.0),),
            attributes={"red": (100,), "green": (120,)},
        )

        scene = PointCloudSceneBuilder().build(point_cloud)

        self.assertIsNone(scene.point_set.rgb_values)
        self.assertEqual(scene.available_coloring_modes, ("z",))


if __name__ == "__main__":
    unittest.main()
