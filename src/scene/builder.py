"""Scene construction owned by the scene layer."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from src.core.models import BasicPointCloud
from src.scene.render_scene import PointCloudRenderScene, ScenePointSet

SceneMetadataInput = Mapping[str, object] | None


@dataclass(frozen=True, slots=True)
class PointCloudSceneBuilder:
    """Build renderable scene content from canonical source-oriented data."""

    def build(
        self,
        point_cloud: BasicPointCloud,
        *,
        scene_metadata: SceneMetadataInput = None,
    ) -> PointCloudRenderScene:
        z_values = tuple(point[2] for point in point_cloud.points)
        intensity_values = self._optional_float_column(point_cloud, "intensity")
        rgb_values = self._optional_rgb_values(point_cloud)

        coloring_modes: list[str] = []
        if rgb_values is not None:
            coloring_modes.append("rgb")
        if intensity_values is not None:
            coloring_modes.append("intensity")
        if point_cloud.point_count > 0:
            coloring_modes.append("z")

        point_set = ScenePointSet(
            positions=point_cloud.points,
            z_values=z_values,
            intensity_values=intensity_values,
            rgb_values=rgb_values,
        )
        derived_scene_metadata = {
            "scene_kind": "point_cloud",
            "source_point_count": point_cloud.point_count,
        }
        if scene_metadata:
            derived_scene_metadata.update(scene_metadata)

        return PointCloudRenderScene(
            point_set=point_set,
            bounds=point_cloud.bounds,
            available_coloring_modes=tuple(coloring_modes),
            source_metadata=point_cloud.metadata,
            scene_metadata=derived_scene_metadata,
        )

    def build_from_display_output(
        self,
        display_output: object,
        *,
        scene_metadata: SceneMetadataInput = None,
    ) -> PointCloudRenderScene:
        """Build scene content from an explicit display-target point-cloud payload."""

        point_cloud = self._point_cloud_from_display_output(display_output)
        self._validate_display_target(point_cloud)
        integration_metadata = self._display_output_metadata(display_output)
        if scene_metadata:
            integration_metadata.update(scene_metadata)
        return self.build(point_cloud, scene_metadata=integration_metadata)

    @staticmethod
    def _optional_float_column(
        point_cloud: BasicPointCloud,
        attribute_name: str,
    ) -> tuple[float, ...] | None:
        column = point_cloud.attribute(attribute_name)
        if column is None:
            return None
        return tuple(float(value) for value in column)

    @staticmethod
    def _optional_rgb_values(point_cloud: BasicPointCloud) -> tuple[tuple[int, int, int], ...] | None:
        red = point_cloud.attribute("red")
        green = point_cloud.attribute("green")
        blue = point_cloud.attribute("blue")
        if red is None or green is None or blue is None:
            return None
        return tuple((int(r), int(g), int(b)) for r, g, b in zip(red, green, blue, strict=True))

    @staticmethod
    def _point_cloud_from_display_output(display_output: object) -> BasicPointCloud:
        point_cloud = getattr(display_output, "point_cloud", None)
        if not isinstance(point_cloud, BasicPointCloud):
            raise ValueError("display_output.point_cloud must be a BasicPointCloud for scene integration")
        return point_cloud

    @staticmethod
    def _validate_display_target(point_cloud: BasicPointCloud) -> None:
        processing_target = point_cloud.metadata.get("processing_target")
        if processing_target is not None and processing_target != "display":
            raise ValueError("scene integration accepts only display-target point clouds")

    @staticmethod
    def _display_output_metadata(display_output: object) -> dict[str, object]:
        integration_metadata: dict[str, object] = {
            "integration_source": "display_output",
        }
        metadata_field_names = (
            ("source_point_count", "display_target_source_point_count"),
            ("retained_point_count", "display_target_retained_point_count"),
            ("decimation_step", "display_target_decimation_step"),
            ("roi_applied", "display_target_roi_applied"),
        )
        for attribute_name, metadata_key in metadata_field_names:
            value = getattr(display_output, attribute_name, None)
            if value is not None:
                integration_metadata[metadata_key] = value
        return integration_metadata


def _diagnostics_metadata(processing_result: object) -> dict[str, object]:
    diagnostics = getattr(processing_result, "diagnostics", None)
    if diagnostics is None:
        return {}

    integration_metadata: dict[str, object] = {}
    messages = getattr(diagnostics, "messages", None)
    if messages is not None:
        integration_metadata["processing_messages"] = tuple(messages)

    metadata = getattr(diagnostics, "metadata", None)
    if metadata is not None:
        integration_metadata["processing_metadata"] = dict(metadata)

    return integration_metadata


def build_render_scene(
    point_cloud: BasicPointCloud,
    *,
    scene_metadata: SceneMetadataInput = None,
) -> PointCloudRenderScene:
    """Convenience wrapper for the default point-cloud scene builder."""

    return PointCloudSceneBuilder().build(point_cloud, scene_metadata=scene_metadata)


def build_render_scene_from_display_output(
    display_output: object,
    *,
    scene_metadata: SceneMetadataInput = None,
) -> PointCloudRenderScene:
    """Build a render scene from display-target processing output."""

    return PointCloudSceneBuilder().build_from_display_output(
        display_output,
        scene_metadata=scene_metadata,
    )


def build_render_scene_from_processing_result(
    processing_result: object,
    *,
    scene_metadata: SceneMetadataInput = None,
) -> PointCloudRenderScene:
    """Build a render scene from a processing result with explicit target awareness."""

    display_output = getattr(processing_result, "display_output", None)
    if getattr(display_output, "point_cloud", None) is None:
        raise ValueError("processing_result.display_output must expose point_cloud as BasicPointCloud for scene integration")

    integration_metadata = _diagnostics_metadata(processing_result)
    if scene_metadata:
        integration_metadata.update(scene_metadata)
    return build_render_scene_from_display_output(display_output, scene_metadata=integration_metadata)


__all__ = [
    "PointCloudSceneBuilder",
    "build_render_scene",
    "build_render_scene_from_display_output",
    "build_render_scene_from_processing_result",
]
