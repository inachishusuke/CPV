"""Tests for the LAS input/output boundary."""

from __future__ import annotations

import struct
import tempfile
from pathlib import Path
import unittest

from src.core.models import BasicPointCloud
from src.io import (
    LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP,
    LasAttributeMappingError,
    UnsupportedLasFormatError,
    load_las_point_cloud,
    save_las_point_cloud,
)


class LasIoTests(unittest.TestCase):
    def test_load_las_point_cloud_maps_point_format_3_dimensions_explicitly(self) -> None:
        points = ((101.0, 202.0, 303.0), (101.5, 199.5, 300.25))
        scale = (0.01, 0.01, 0.01)
        offset = (100.0, 200.0, 300.0)
        records = [
            {
                "point": points[0],
                "intensity": 1200,
                "return_number": 2,
                "number_of_returns": 4,
                "scan_direction_flag": True,
                "edge_of_flight_line": False,
                "classification": 5,
                "synthetic": False,
                "key_point": True,
                "withheld": False,
                "scan_angle_rank": -2,
                "user_data": 7,
                "point_source_id": 42,
                "gps_time": 123.5,
                "red": 100,
                "green": 200,
                "blue": 300,
            },
            {
                "point": points[1],
                "intensity": 1300,
                "return_number": 4,
                "number_of_returns": 4,
                "scan_direction_flag": False,
                "edge_of_flight_line": True,
                "classification": 6,
                "synthetic": True,
                "key_point": False,
                "withheld": True,
                "scan_angle_rank": 3,
                "user_data": 9,
                "point_source_id": 43,
                "gps_time": 124.5,
                "red": 400,
                "green": 500,
                "blue": 600,
            },
        ]

        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "sample.las"
            las_path.write_bytes(_build_test_las_bytes(records, point_format=3, scale=scale, offset=offset))

            point_cloud = load_las_point_cloud(las_path)

        self.assertEqual(point_cloud.points, points)
        for las_dimension, attribute_name in LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP[3].items():
            expected_values = tuple(record[las_dimension] for record in records)
            self.assertEqual(point_cloud.attributes[attribute_name], expected_values)
        self.assertEqual(point_cloud.metadata["las_version"], "1.2")
        self.assertEqual(point_cloud.metadata["las_point_format"], 3)
        self.assertEqual(point_cloud.metadata["las_scale"], scale)
        self.assertEqual(point_cloud.metadata["las_offset"], offset)

    def test_save_las_point_cloud_round_trips_basic_point_cloud(self) -> None:
        point_cloud = BasicPointCloud(
            points=((1.0, 2.0, 3.0), (4.0, 5.0, 6.0)),
            attributes={
                "intensity": (10, 20),
                "return_number": (1, 1),
                "number_of_returns": (1, 1),
                "classification": (2, 2),
                "gps_time": (11.5, 12.5),
                "red": (1000, 2000),
                "green": (1100, 2100),
                "blue": (1200, 2200),
            },
            metadata={
                "las_scale": (0.001, 0.001, 0.001),
                "las_offset": (0.0, 0.0, 0.0),
                "las_system_identifier": "unit-test",
                "las_generating_software": "unit-test",
            },
        )

        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "roundtrip.las"
            save_las_point_cloud(point_cloud, las_path)
            reloaded = load_las_point_cloud(las_path)

        self.assertEqual(reloaded.points, point_cloud.points)
        self.assertEqual(reloaded.attributes["gps_time"], point_cloud.attributes["gps_time"])
        self.assertEqual(reloaded.attributes["red"], point_cloud.attributes["red"])
        self.assertEqual(reloaded.attributes["green"], point_cloud.attributes["green"])
        self.assertEqual(reloaded.attributes["blue"], point_cloud.attributes["blue"])
        self.assertEqual(reloaded.metadata["las_point_format"], 3)
        self.assertEqual(reloaded.metadata["las_system_identifier"], "unit-test")

    def test_load_las_point_cloud_rejects_unsupported_point_format(self) -> None:
        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "unsupported.las"
            las_path.write_bytes(_build_test_las_bytes([], point_format=6))

            with self.assertRaisesRegex(UnsupportedLasFormatError, "unsupported LAS point format 6"):
                load_las_point_cloud(las_path)

    def test_save_las_point_cloud_rejects_partial_rgb_columns(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0),),
            attributes={"red": (100,), "green": (200,)},
        )

        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "partial-rgb.las"
            with self.assertRaisesRegex(
                LasAttributeMappingError,
                "red, green, and blue together",
            ):
                save_las_point_cloud(point_cloud, las_path)

    def test_save_las_point_cloud_rejects_attributes_outside_explicit_mapping(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0),),
            attributes={"intensity": (100,), "temperature": (22.5,)},
        )

        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "unsupported-attribute.las"
            with self.assertRaisesRegex(
                LasAttributeMappingError,
                "cannot represent BasicPointCloud attributes: temperature",
            ):
                save_las_point_cloud(point_cloud, las_path)

    def test_save_las_point_cloud_rejects_user_data_outside_byte_range(self) -> None:
        point_cloud = BasicPointCloud(
            points=((0.0, 0.0, 0.0),),
            attributes={"user_data": (256,)},
        )

        with _workspace_tempdir() as temp_dir:
            las_path = Path(temp_dir) / "user-data-overflow.las"
            with self.assertRaisesRegex(
                LasAttributeMappingError,
                "attribute 'user_data' value 256 is outside LAS unsigned range 0..255",
            ):
                save_las_point_cloud(point_cloud, las_path)


def _build_test_las_bytes(
    records: list[dict[str, object]],
    *,
    point_format: int,
    scale: tuple[float, float, float] = (0.01, 0.01, 0.01),
    offset: tuple[float, float, float] = (0.0, 0.0, 0.0),
) -> bytes:
    header_size = 227
    point_record_length = {0: 20, 1: 28, 2: 26, 3: 34, 6: 30}[point_format]
    point_count = len(records)
    bounds = _bounds(records)

    header = bytearray()
    header.extend(
        struct.pack(
            "<4sHH16sBB32s32sHHHLI",
            b"LASF",
            0,
            0,
            b"\x00" * 16,
            1,
            2,
            b"test-system".ljust(32, b"\x00"),
            b"test-software".ljust(32, b"\x00"),
            0,
            0,
            header_size,
            header_size,
            0,
        )
    )
    header.extend(struct.pack("<BH", point_format, point_record_length))
    header.extend(struct.pack("<L", point_count))
    header.extend(struct.pack("<5L", *_counts_by_return(records)))
    header.extend(struct.pack("<3d", *scale))
    header.extend(struct.pack("<3d", *offset))
    header.extend(struct.pack("<6d", *bounds))

    payload = bytearray()
    for record in records:
        raw_x = int(round((float(record["point"][0]) - offset[0]) / scale[0]))
        raw_y = int(round((float(record["point"][1]) - offset[1]) / scale[1]))
        raw_z = int(round((float(record["point"][2]) - offset[2]) / scale[2]))
        bit_flags = (
            int(record.get("return_number", 0))
            | (int(record.get("number_of_returns", 0)) << 3)
            | (int(bool(record.get("scan_direction_flag", False))) << 6)
            | (int(bool(record.get("edge_of_flight_line", False))) << 7)
        )
        classification_byte = (
            int(record.get("classification", 0))
            | (int(bool(record.get("synthetic", False))) << 5)
            | (int(bool(record.get("key_point", False))) << 6)
            | (int(bool(record.get("withheld", False))) << 7)
        )

        if point_format == 3:
            payload.extend(
                struct.pack(
                    "<iiiHBBbBHdHHH",
                    raw_x,
                    raw_y,
                    raw_z,
                    int(record.get("intensity", 0)),
                    bit_flags,
                    classification_byte,
                    int(record.get("scan_angle_rank", 0)),
                    int(record.get("user_data", 0)),
                    int(record.get("point_source_id", 0)),
                    float(record.get("gps_time", 0.0)),
                    int(record.get("red", 0)),
                    int(record.get("green", 0)),
                    int(record.get("blue", 0)),
                )
            )

    if point_format == 6:
        payload.extend(b"\x00" * point_record_length * point_count)

    return bytes(header + payload)


def _workspace_tempdir() -> tempfile.TemporaryDirectory[str]:
    return tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)


def _counts_by_return(records: list[dict[str, object]]) -> tuple[int, int, int, int, int]:
    counts = [0, 0, 0, 0, 0]
    for record in records:
        return_number = int(record.get("return_number", 0))
        if 1 <= return_number <= 5:
            counts[return_number - 1] += 1
    return tuple(counts)


def _bounds(records: list[dict[str, object]]) -> tuple[float, float, float, float, float, float]:
    if not records:
        return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0)

    xs = [float(record["point"][0]) for record in records]
    ys = [float(record["point"][1]) for record in records]
    zs = [float(record["point"][2]) for record in records]
    return (max(xs), min(xs), max(ys), min(ys), max(zs), min(zs))


if __name__ == "__main__":
    unittest.main()
