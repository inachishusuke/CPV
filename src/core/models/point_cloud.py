"""Source-oriented point-cloud foundations owned by the core layer."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Mapping

from src.core.contracts import MetadataMap

Point3D = tuple[float, float, float]
AttributeColumn = tuple[object, ...]
AttributeTable = Mapping[str, AttributeColumn]


@dataclass(frozen=True, slots=True)
class PointCloudBounds:
    """Axis-aligned bounds for canonical source data."""

    min_x: float
    min_y: float
    min_z: float
    max_x: float
    max_y: float
    max_z: float

    @classmethod
    def from_points(cls, points: tuple[Point3D, ...]) -> "PointCloudBounds | None":
        """Compute bounds when at least one point exists."""

        if not points:
            return None

        xs = tuple(point[0] for point in points)
        ys = tuple(point[1] for point in points)
        zs = tuple(point[2] for point in points)
        return cls(
            min_x=min(xs),
            min_y=min(ys),
            min_z=min(zs),
            max_x=max(xs),
            max_y=max(ys),
            max_z=max(zs),
        )


@dataclass(frozen=True, slots=True)
class BasicPointCloud:
    """Immutable source-facing point-cloud container for IO and processing."""

    points: tuple[Point3D, ...] = ()
    attributes: AttributeTable = field(default_factory=dict)
    metadata: MetadataMap = field(default_factory=dict)
    bounds: PointCloudBounds | None = None

    def __post_init__(self) -> None:
        normalized_points = tuple(self._normalize_point(point) for point in self.points)
        expected_length = len(normalized_points)

        normalized_attributes = {
            name: tuple(column) for name, column in dict(self.attributes).items()
        }
        for name, column in normalized_attributes.items():
            if len(column) != expected_length:
                raise ValueError(
                    f"attribute column '{name}' has length {len(column)} "
                    f"but expected {expected_length}"
                )

        normalized_metadata = dict(self.metadata)
        computed_bounds = self.bounds or PointCloudBounds.from_points(normalized_points)

        object.__setattr__(self, "points", normalized_points)
        object.__setattr__(self, "attributes", MappingProxyType(normalized_attributes))
        object.__setattr__(self, "metadata", MappingProxyType(normalized_metadata))
        object.__setattr__(self, "bounds", computed_bounds)

    @property
    def point_count(self) -> int:
        """Return the number of canonical source points."""

        return len(self.points)

    def attribute(self, name: str) -> AttributeColumn | None:
        """Return a named attribute column when present."""

        return self.attributes.get(name)

    @staticmethod
    def _normalize_point(point: Point3D) -> Point3D:
        if len(point) != 3:
            raise ValueError("each point must contain exactly three coordinates")
        x, y, z = point
        return (float(x), float(y), float(z))


__all__ = ["AttributeColumn", "AttributeTable", "BasicPointCloud", "Point3D", "PointCloudBounds"]
