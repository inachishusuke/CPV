"""Processing behavior for MVP decimation and ROI workflows."""

from __future__ import annotations

from dataclasses import dataclass

from src.core.contracts import ProcessingDiagnostics, ProcessingResult
from src.core.models import BasicPointCloud


@dataclass(frozen=True, slots=True)
class AxisAlignedRoi:
    """Axis-aligned ROI for MVP processing filters."""

    min_x: float
    min_y: float
    min_z: float
    max_x: float
    max_y: float
    max_z: float

    def contains(self, point: tuple[float, float, float]) -> bool:
        """Return whether a point lies within the ROI bounds."""

        return (
            self.min_x <= point[0] <= self.max_x
            and self.min_y <= point[1] <= self.max_y
            and self.min_z <= point[2] <= self.max_z
        )


@dataclass(frozen=True, slots=True)
class ProcessingSettings:
    """Deterministic processing configuration for display and export targets."""

    display_decimation_step: int = 1
    export_decimation_step: int = 1
    roi: AxisAlignedRoi | None = None

    def __post_init__(self) -> None:
        if self.display_decimation_step < 1:
            raise ValueError("display_decimation_step must be >= 1")
        if self.export_decimation_step < 1:
            raise ValueError("export_decimation_step must be >= 1")


@dataclass(frozen=True, slots=True)
class DisplayPointCloudOutput:
    """Display-target processing output kept distinct from export output."""

    point_cloud: BasicPointCloud
    source_point_count: int
    retained_point_count: int
    decimation_step: int
    roi_applied: bool


@dataclass(frozen=True, slots=True)
class ExportPointCloudOutput:
    """Export-target processing output kept distinct from display output."""

    point_cloud: BasicPointCloud
    source_point_count: int
    retained_point_count: int
    decimation_step: int
    roi_applied: bool


@dataclass(frozen=True, slots=True)
class PointCloudProcessor:
    """Produce explicit display-target and export-target outputs from canonical source data."""

    def process(
        self,
        source_point_cloud: BasicPointCloud,
        settings: ProcessingSettings | None = None,
    ) -> ProcessingResult:
        effective_settings = settings or ProcessingSettings()
        roi_indices = self._roi_indices(source_point_cloud, effective_settings.roi)
        display_indices = self._decimated_indices(roi_indices, effective_settings.display_decimation_step)
        export_indices = self._decimated_indices(roi_indices, effective_settings.export_decimation_step)

        display_point_cloud = self._subset_point_cloud(
            source_point_cloud,
            display_indices,
            target_name="display",
            decimation_step=effective_settings.display_decimation_step,
            roi_applied=effective_settings.roi is not None,
        )
        export_point_cloud = self._subset_point_cloud(
            source_point_cloud,
            export_indices,
            target_name="export",
            decimation_step=effective_settings.export_decimation_step,
            roi_applied=effective_settings.roi is not None,
        )

        diagnostics = ProcessingDiagnostics(
            messages=self._diagnostic_messages(
                source_count=source_point_cloud.point_count,
                roi_count=len(roi_indices),
                settings=effective_settings,
                display_count=display_point_cloud.point_count,
                export_count=export_point_cloud.point_count,
            ),
            metadata={
                "source_point_count": source_point_cloud.point_count,
                "roi_retained_point_count": len(roi_indices),
                "display_retained_point_count": display_point_cloud.point_count,
                "export_retained_point_count": export_point_cloud.point_count,
                "display_decimation_step": effective_settings.display_decimation_step,
                "export_decimation_step": effective_settings.export_decimation_step,
                "roi_applied": effective_settings.roi is not None,
            },
        )

        return ProcessingResult(
            display_output=DisplayPointCloudOutput(
                point_cloud=display_point_cloud,
                source_point_count=source_point_cloud.point_count,
                retained_point_count=display_point_cloud.point_count,
                decimation_step=effective_settings.display_decimation_step,
                roi_applied=effective_settings.roi is not None,
            ),
            export_output=ExportPointCloudOutput(
                point_cloud=export_point_cloud,
                source_point_count=source_point_cloud.point_count,
                retained_point_count=export_point_cloud.point_count,
                decimation_step=effective_settings.export_decimation_step,
                roi_applied=effective_settings.roi is not None,
            ),
            diagnostics=diagnostics,
        )

    @staticmethod
    def _roi_indices(source_point_cloud: BasicPointCloud, roi: AxisAlignedRoi | None) -> tuple[int, ...]:
        if roi is None:
            return tuple(range(source_point_cloud.point_count))
        return tuple(index for index, point in enumerate(source_point_cloud.points) if roi.contains(point))

    @staticmethod
    def _decimated_indices(indices: tuple[int, ...], step: int) -> tuple[int, ...]:
        return tuple(index for position, index in enumerate(indices) if position % step == 0)

    @staticmethod
    def _subset_point_cloud(
        source_point_cloud: BasicPointCloud,
        indices: tuple[int, ...],
        *,
        target_name: str,
        decimation_step: int,
        roi_applied: bool,
    ) -> BasicPointCloud:
        points = tuple(source_point_cloud.points[index] for index in indices)
        attributes = {
            name: tuple(column[index] for index in indices)
            for name, column in source_point_cloud.attributes.items()
        }
        metadata = dict(source_point_cloud.metadata)
        metadata.update(
            {
                "processing_target": target_name,
                "processing_source_point_count": source_point_cloud.point_count,
                "processing_retained_point_count": len(indices),
                "processing_decimation_step": decimation_step,
                "processing_roi_applied": roi_applied,
            }
        )
        return BasicPointCloud(points=points, attributes=attributes, metadata=metadata)

    @staticmethod
    def _diagnostic_messages(
        *,
        source_count: int,
        roi_count: int,
        settings: ProcessingSettings,
        display_count: int,
        export_count: int,
    ) -> tuple[str, ...]:
        messages = [f"Source point count: {source_count}."]
        if settings.roi is not None:
            messages.append(f"ROI retained {roi_count} points.")
        else:
            messages.append("ROI not applied.")
        messages.append(
            f"Display target retained {display_count} points with step {settings.display_decimation_step}."
        )
        messages.append(
            f"Export target retained {export_count} points with step {settings.export_decimation_step}."
        )
        return tuple(messages)


def process_point_cloud(
    source_point_cloud: BasicPointCloud,
    settings: ProcessingSettings | None = None,
) -> ProcessingResult:
    """Convenience wrapper for the default processing pipeline."""

    return PointCloudProcessor().process(source_point_cloud, settings=settings)


__all__ = [
    "AxisAlignedRoi",
    "DisplayPointCloudOutput",
    "ExportPointCloudOutput",
    "PointCloudProcessor",
    "ProcessingSettings",
    "process_point_cloud",
]
