"""Tests for desktop renderer behavior and viewer-state boundaries."""

from __future__ import annotations

import unittest
from dataclasses import fields, is_dataclass

from src.core.contracts import RenderViewOptions, ViewerState
from src.core.models import BasicPointCloud
from src.platform.desktop import DesktopRenderer, DesktopViewerState
from src.scene import PointCloudRenderScene, ScenePointSet, build_render_scene


class DesktopRendererTests(unittest.TestCase):
    def test_desktop_renderer_consumes_point_cloud_render_scene_with_rgb_view_options(self) -> None:
        point_cloud = BasicPointCloud(
            points=((1.0, 2.0, 3.0), (4.0, 6.0, 9.0)),
            attributes={
                "red": (257, 65535),
                "green": (514, 128),
                "blue": (771, 0),
            },
        )
        scene = build_render_scene(point_cloud)
        renderer = DesktopRenderer()
        view_options = RenderViewOptions(
            coloring_mode="rgb",
            point_size=2.5,
            toggles={"show_bounds": True},
        )
        viewer_state = DesktopViewerState(
            focus_point=(0.0, 0.0, 0.0),
            pan_offset=(10.0, -5.0),
            zoom=2.0,
            viewport_size=(100, 80),
        )

        frame = renderer.render(scene, view_options, viewer_state)

        self.assertEqual(frame.viewport_size, (100, 80))
        self.assertEqual(frame.active_coloring_mode, "rgb")
        self.assertEqual(frame.point_count, 2)
        self.assertEqual(frame.rendered_points[0].screen_position, (72.0, 46.0))
        self.assertEqual(frame.rendered_points[0].color, (1, 2, 3))
        self.assertEqual(frame.rendered_points[1].color, (255, 128, 0))
        self.assertEqual(frame.rendered_points[0].point_size, 2.5)
        self.assertIsNotNone(frame.bounds_overlay)

    def test_desktop_renderer_falls_back_to_available_scene_coloring_mode(self) -> None:
        point_cloud = BasicPointCloud(points=((0.0, 0.0, 10.0), (0.0, 0.0, 20.0)))
        scene = build_render_scene(point_cloud)
        renderer = DesktopRenderer()
        view_options = RenderViewOptions(coloring_mode="rgb")
        viewer_state = DesktopViewerState()

        frame = renderer.render(scene, view_options, viewer_state)

        self.assertEqual(frame.active_coloring_mode, "z")
        self.assertEqual(frame.rendered_points[0].color, (0, 64, 255))
        self.assertEqual(frame.rendered_points[1].color, (255, 64, 0))

    def test_desktop_viewer_state_stays_transient_and_not_app_truth(self) -> None:
        self.assertTrue(is_dataclass(DesktopViewerState))
        self.assertIsInstance(DesktopViewerState(), ViewerState)
        self.assertEqual(
            [field.name for field in fields(DesktopViewerState)],
            ["focus_point", "pan_offset", "zoom", "viewport_size"],
        )
        self.assertNotIn("active_render_scene", [field.name for field in fields(DesktopViewerState)])
        self.assertNotIn("active_point_cloud", [field.name for field in fields(DesktopViewerState)])
        self.assertNotIn("workflow_settings", [field.name for field in fields(DesktopViewerState)])

    def test_desktop_renderer_does_not_mutate_scene_or_view_options(self) -> None:
        point_cloud = BasicPointCloud(
            points=((2.0, 3.0, 4.0),),
            attributes={"intensity": (42,)},
        )
        scene = build_render_scene(point_cloud)
        view_options = RenderViewOptions(coloring_mode="intensity", point_size=3.0)
        renderer = DesktopRenderer()

        frame = renderer.render(scene, view_options, DesktopViewerState())

        self.assertEqual(scene.point_count, 1)
        self.assertEqual(scene.available_coloring_modes, ("intensity", "z"))
        self.assertEqual(view_options.coloring_mode, "intensity")
        self.assertEqual(frame.rendered_points[0].color, (255, 255, 255))

    def test_desktop_renderer_consumes_point_cloud_render_scene_directly(self) -> None:
        scene = PointCloudRenderScene(
            point_set=ScenePointSet(
                positions=((1.5, -2.0, 7.0),),
                z_values=(7.0,),
                rgb_values=((1024, 2048, 4096),),
            ),
            available_coloring_modes=("rgb", "z"),
            scene_metadata={"scene_kind": "point_cloud", "source_point_count": 1},
        )
        renderer = DesktopRenderer()
        view_options = RenderViewOptions(coloring_mode="rgb", point_size=4.0)
        viewer_state = DesktopViewerState(
            focus_point=(1.0, -1.0, 5.0),
            pan_offset=(2.0, -3.0),
            zoom=10.0,
            viewport_size=(200, 100),
        )

        frame = renderer.render(scene, view_options, viewer_state)

        self.assertEqual(frame.active_coloring_mode, "rgb")
        self.assertEqual(frame.point_count, 1)
        self.assertEqual(frame.rendered_points[0].screen_position, (125.0, 90.0))
        self.assertEqual(frame.rendered_points[0].depth, 2.0)
        self.assertEqual(frame.rendered_points[0].color, (4, 8, 16))
        self.assertEqual(scene.scene_metadata["source_point_count"], 1)
        self.assertEqual(view_options.point_size, 4.0)

    def test_desktop_viewer_state_stays_separate_from_render_view_options(self) -> None:
        field_names = [field.name for field in fields(DesktopViewerState)]

        self.assertNotIn("coloring_mode", field_names)
        self.assertNotIn("point_size", field_names)
        self.assertNotIn("toggles", field_names)


if __name__ == "__main__":
    unittest.main()
