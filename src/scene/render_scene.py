"""Concrete scene content owned by the scene layer."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Mapping

from src.core.models.point_cloud import Point3D, PointCloudBounds

SceneMetadata = Mapping[str, object]
RgbTuple = tuple[int, int, int]


@dataclass(frozen=True, slots=True)
class ScenePointSet:
    """Renderable point-set content derived from canonical source data."""

    positions: tuple[Point3D, ...] = ()
    z_values: tuple[float, ...] = ()
    intensity_values: tuple[float, ...] | None = None
    rgb_values: tuple[RgbTuple, ...] | None = None

    def __post_init__(self) -> None:
        normalized_positions = tuple(
            (float(point[0]), float(point[1]), float(point[2])) for point in self.positions
        )
        expected_length = len(normalized_positions)
        normalized_z_values = tuple(float(value) for value in self.z_values)
        if len(normalized_z_values) != expected_length:
            raise ValueError("z_values must match the number of scene positions")

        normalized_intensity_values = None
        if self.intensity_values is not None:
            normalized_intensity_values = tuple(float(value) for value in self.intensity_values)
            if len(normalized_intensity_values) != expected_length:
                raise ValueError("intensity_values must match the number of scene positions")

        normalized_rgb_values = None
        if self.rgb_values is not None:
            normalized_rgb_values = tuple(
                (int(rgb[0]), int(rgb[1]), int(rgb[2])) for rgb in self.rgb_values
            )
            if len(normalized_rgb_values) != expected_length:
                raise ValueError("rgb_values must match the number of scene positions")

        object.__setattr__(self, "positions", normalized_positions)
        object.__setattr__(self, "z_values", normalized_z_values)
        object.__setattr__(self, "intensity_values", normalized_intensity_values)
        object.__setattr__(self, "rgb_values", normalized_rgb_values)

    @property
    def point_count(self) -> int:
        """Return the number of renderable points in the scene."""

        return len(self.positions)


@dataclass(frozen=True, slots=True)
class PointCloudRenderScene:
    """Canonical renderable scene content derived from point-cloud inputs."""

    point_set: ScenePointSet
    bounds: PointCloudBounds | None = None
    available_coloring_modes: tuple[str, ...] = ()
    source_metadata: SceneMetadata = field(default_factory=dict)
    scene_metadata: SceneMetadata = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "available_coloring_modes", tuple(self.available_coloring_modes))
        object.__setattr__(self, "source_metadata", MappingProxyType(dict(self.source_metadata)))
        object.__setattr__(self, "scene_metadata", MappingProxyType(dict(self.scene_metadata)))

    @property
    def point_count(self) -> int:
        """Return the number of renderable points described by this scene."""

        return self.point_set.point_count


__all__ = ["PointCloudRenderScene", "RgbTuple", "SceneMetadata", "ScenePointSet"]
