"""LAS input/output helpers for the MVP source-data boundary.

`X`, `Y`, and `Z` are mapped into `BasicPointCloud.points`.
All other supported LAS dimensions are mapped explicitly into
`BasicPointCloud.attributes` using `LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP`.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import struct
from typing import BinaryIO, Mapping

from src.core.models import BasicPointCloud, PointCloudBounds

PathLike = str | Path

_HEADER_PREFIX = struct.Struct("<4sHH16sBB32s32sHHHLI")
_HEADER_SCALES_OFFSETS = struct.Struct("<3d3d")
_HEADER_BOUNDS = struct.Struct("<6d")
_POINT_STRUCTS = {
    0: struct.Struct("<iiiHBBbBH"),
    1: struct.Struct("<iiiHBBbBHd"),
    2: struct.Struct("<iiiHBBbBHHHH"),
    3: struct.Struct("<iiiHBBbBHdHHH"),
}
_POINT_RECORD_LENGTHS = {point_format: point_struct.size for point_format, point_struct in _POINT_STRUCTS.items()}
_SUPPORTED_VERSIONS = {(1, 2), (1, 3)}

# `X`, `Y`, and `Z` always populate `BasicPointCloud.points`, so only
# non-coordinate LAS dimensions appear in this attribute mapping table.
LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP: dict[int, dict[str, str]] = {
    0: {
        "intensity": "intensity",
        "return_number": "return_number",
        "number_of_returns": "number_of_returns",
        "scan_direction_flag": "scan_direction_flag",
        "edge_of_flight_line": "edge_of_flight_line",
        "classification": "classification",
        "synthetic": "synthetic",
        "key_point": "key_point",
        "withheld": "withheld",
        "scan_angle_rank": "scan_angle_rank",
        "user_data": "user_data",
        "point_source_id": "point_source_id",
    },
    1: {
        "intensity": "intensity",
        "return_number": "return_number",
        "number_of_returns": "number_of_returns",
        "scan_direction_flag": "scan_direction_flag",
        "edge_of_flight_line": "edge_of_flight_line",
        "classification": "classification",
        "synthetic": "synthetic",
        "key_point": "key_point",
        "withheld": "withheld",
        "scan_angle_rank": "scan_angle_rank",
        "user_data": "user_data",
        "point_source_id": "point_source_id",
        "gps_time": "gps_time",
    },
    2: {
        "intensity": "intensity",
        "return_number": "return_number",
        "number_of_returns": "number_of_returns",
        "scan_direction_flag": "scan_direction_flag",
        "edge_of_flight_line": "edge_of_flight_line",
        "classification": "classification",
        "synthetic": "synthetic",
        "key_point": "key_point",
        "withheld": "withheld",
        "scan_angle_rank": "scan_angle_rank",
        "user_data": "user_data",
        "point_source_id": "point_source_id",
        "red": "red",
        "green": "green",
        "blue": "blue",
    },
    3: {
        "intensity": "intensity",
        "return_number": "return_number",
        "number_of_returns": "number_of_returns",
        "scan_direction_flag": "scan_direction_flag",
        "edge_of_flight_line": "edge_of_flight_line",
        "classification": "classification",
        "synthetic": "synthetic",
        "key_point": "key_point",
        "withheld": "withheld",
        "scan_angle_rank": "scan_angle_rank",
        "user_data": "user_data",
        "point_source_id": "point_source_id",
        "gps_time": "gps_time",
        "red": "red",
        "green": "green",
        "blue": "blue",
    },
}


class LasError(Exception):
    """Base error for LAS input/output failures."""


class InvalidLasFileError(LasError):
    """Raised when a LAS file is structurally invalid."""


class UnsupportedLasFormatError(LasError):
    """Raised when a LAS variant is outside the MVP-supported subset."""


class LasAttributeMappingError(LasError):
    """Raised when BasicPointCloud attributes cannot be expressed in LAS."""


@dataclass(frozen=True, slots=True)
class _LasHeader:
    version_major: int
    version_minor: int
    header_size: int
    offset_to_point_data: int
    point_format: int
    point_record_length: int
    point_count: int
    scale: tuple[float, float, float]
    offset: tuple[float, float, float]
    system_identifier: str
    generating_software: str
    file_source_id: int
    global_encoding: int


def load_las_point_cloud(path: PathLike) -> BasicPointCloud:
    """Load a supported LAS file into the canonical source-data container."""

    source_path = Path(path)
    with source_path.open("rb") as handle:
        header = _read_header(handle)
        point_records = _read_point_records(handle, header)

    points = tuple(record["point"] for record in point_records)
    attributes = _collect_attributes(point_records, LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP[header.point_format])
    metadata = {
        "source_format": "las",
        "source_path": str(source_path),
        "las_version": f"{header.version_major}.{header.version_minor}",
        "las_point_format": header.point_format,
        "las_point_record_length": header.point_record_length,
        "las_scale": header.scale,
        "las_offset": header.offset,
        "las_system_identifier": header.system_identifier,
        "las_generating_software": header.generating_software,
        "las_file_source_id": header.file_source_id,
        "las_global_encoding": header.global_encoding,
        "las_extra_bytes_per_point": header.point_record_length - _POINT_RECORD_LENGTHS[header.point_format],
    }
    return BasicPointCloud(points=points, attributes=attributes, metadata=metadata)


def save_las_point_cloud(
    point_cloud: BasicPointCloud,
    path: PathLike,
    *,
    point_format: int | None = None,
    version: tuple[int, int] | None = None,
) -> None:
    """Persist a canonical point cloud to the MVP-supported LAS subset."""

    selected_point_format = _resolve_point_format(point_cloud, point_format)
    if selected_point_format not in LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP:
        raise UnsupportedLasFormatError(f"unsupported LAS point format for export: {selected_point_format}")
    _validate_export_attributes(point_cloud, selected_point_format)

    selected_version = _resolve_version(version, point_cloud.metadata)
    scale = _resolve_triplet(point_cloud.metadata, "las_scale", default=(0.001, 0.001, 0.001))
    offset = _resolve_triplet(
        point_cloud.metadata,
        "las_offset",
        default=_default_offset(point_cloud.bounds),
    )

    header_bytes = _build_header_bytes(
        point_cloud=point_cloud,
        point_format=selected_point_format,
        version=selected_version,
        scale=scale,
        offset=offset,
    )
    destination = Path(path)
    with destination.open("wb") as handle:
        handle.write(header_bytes)
        _write_point_records(handle, point_cloud, selected_point_format, scale=scale, offset=offset)


def _read_header(handle: BinaryIO) -> _LasHeader:
    prefix = handle.read(_HEADER_PREFIX.size)
    if len(prefix) != _HEADER_PREFIX.size:
        raise InvalidLasFileError("LAS header is truncated before the fixed prefix")

    (
        signature,
        file_source_id,
        global_encoding,
        _project_id_first_half,
        version_major,
        version_minor,
        system_identifier_raw,
        generating_software_raw,
        _creation_day,
        _creation_year,
        header_size,
        offset_to_point_data,
        _num_variable_length_records,
    ) = _HEADER_PREFIX.unpack(prefix)

    if signature != b"LASF":
        raise InvalidLasFileError("file signature is not LASF")
    if (version_major, version_minor) not in _SUPPORTED_VERSIONS:
        raise UnsupportedLasFormatError(
            f"unsupported LAS version {version_major}.{version_minor}; supported versions are 1.2 and 1.3"
        )

    point_format_bytes = handle.read(3)
    if len(point_format_bytes) != 3:
        raise InvalidLasFileError("LAS header is truncated before the point-data format section")
    point_format, point_record_length = struct.unpack("<BH", point_format_bytes)

    if point_format not in _POINT_STRUCTS:
        raise UnsupportedLasFormatError(
            f"unsupported LAS point format {point_format}; supported point formats are 0-3"
        )
    if point_record_length < _POINT_RECORD_LENGTHS[point_format]:
        raise InvalidLasFileError(
            f"point record length {point_record_length} is smaller than the minimum for format {point_format}"
        )

    point_count_bytes = handle.read(4 + (5 * 4))
    if len(point_count_bytes) != 24:
        raise InvalidLasFileError("LAS header is truncated before point counts")
    point_count = struct.unpack("<L", point_count_bytes[:4])[0]

    scales_offsets = handle.read(_HEADER_SCALES_OFFSETS.size)
    bounds_bytes = handle.read(_HEADER_BOUNDS.size)
    if len(scales_offsets) != _HEADER_SCALES_OFFSETS.size or len(bounds_bytes) != _HEADER_BOUNDS.size:
        raise InvalidLasFileError("LAS header is truncated before scales, offsets, or bounds")

    scale = struct.unpack("<3d", scales_offsets[:24])
    offset = struct.unpack("<3d", scales_offsets[24:])

    current_position = handle.tell()
    if header_size < current_position:
        raise InvalidLasFileError("LAS header size is smaller than the parsed header content")
    handle.seek(header_size)

    return _LasHeader(
        version_major=version_major,
        version_minor=version_minor,
        header_size=header_size,
        offset_to_point_data=offset_to_point_data,
        point_format=point_format,
        point_record_length=point_record_length,
        point_count=point_count,
        scale=scale,
        offset=offset,
        system_identifier=_decode_las_string(system_identifier_raw),
        generating_software=_decode_las_string(generating_software_raw),
        file_source_id=file_source_id,
        global_encoding=global_encoding,
    )


def _read_point_records(handle: BinaryIO, header: _LasHeader) -> list[dict[str, object]]:
    handle.seek(header.offset_to_point_data)
    point_struct = _POINT_STRUCTS[header.point_format]
    point_records: list[dict[str, object]] = []

    for _ in range(header.point_count):
        raw_record = handle.read(header.point_record_length)
        if len(raw_record) != header.point_record_length:
            raise InvalidLasFileError("LAS point data is truncated")

        point_fields = point_struct.unpack_from(raw_record)
        record = _decode_point_record(
            point_format=header.point_format,
            point_fields=point_fields,
            scale=header.scale,
            offset=header.offset,
        )
        point_records.append(record)

    return point_records


def _decode_point_record(
    *,
    point_format: int,
    point_fields: tuple[object, ...],
    scale: tuple[float, float, float],
    offset: tuple[float, float, float],
) -> dict[str, object]:
    raw_x, raw_y, raw_z = point_fields[0:3]
    point = (
        (raw_x * scale[0]) + offset[0],
        (raw_y * scale[1]) + offset[1],
        (raw_z * scale[2]) + offset[2],
    )
    intensity = int(point_fields[3])
    bit_flags = int(point_fields[4])
    classification_byte = int(point_fields[5])
    scan_angle_rank = int(point_fields[6])
    user_data = int(point_fields[7])
    point_source_id = int(point_fields[8])

    record: dict[str, object] = {
        "point": point,
        "intensity": intensity,
        "return_number": bit_flags & 0b00000111,
        "number_of_returns": (bit_flags >> 3) & 0b00000111,
        "scan_direction_flag": bool((bit_flags >> 6) & 0b1),
        "edge_of_flight_line": bool((bit_flags >> 7) & 0b1),
        "classification": classification_byte & 0b00011111,
        "synthetic": bool((classification_byte >> 5) & 0b1),
        "key_point": bool((classification_byte >> 6) & 0b1),
        "withheld": bool((classification_byte >> 7) & 0b1),
        "scan_angle_rank": scan_angle_rank,
        "user_data": user_data,
        "point_source_id": point_source_id,
    }

    if point_format in (1, 3):
        gps_time_index = 9
        record["gps_time"] = float(point_fields[gps_time_index])
    if point_format == 2:
        rgb_index = 9
        red, green, blue = point_fields[rgb_index : rgb_index + 3]
        record["red"] = int(red)
        record["green"] = int(green)
        record["blue"] = int(blue)
    if point_format == 3:
        rgb_index = 10
        red, green, blue = point_fields[rgb_index : rgb_index + 3]
        record["red"] = int(red)
        record["green"] = int(green)
        record["blue"] = int(blue)

    return record


def _collect_attributes(
    point_records: list[dict[str, object]],
    mapping: Mapping[str, str],
) -> dict[str, tuple[object, ...]]:
    attributes: dict[str, tuple[object, ...]] = {}
    for las_dimension, attribute_name in mapping.items():
        attributes[attribute_name] = tuple(record[las_dimension] for record in point_records)
    return attributes


def _resolve_point_format(point_cloud: BasicPointCloud, point_format: int | None) -> int:
    has_gps_time = "gps_time" in point_cloud.attributes
    has_any_rgb = any(channel in point_cloud.attributes for channel in ("red", "green", "blue"))
    has_full_rgb = all(channel in point_cloud.attributes for channel in ("red", "green", "blue"))

    if has_any_rgb and not has_full_rgb:
        raise LasAttributeMappingError("LAS export requires red, green, and blue together when RGB is present")

    minimum_format = 0
    if has_gps_time:
        minimum_format = 1
    if has_full_rgb:
        minimum_format = 3 if has_gps_time else 2

    candidate = minimum_format if point_format is None else point_format

    if candidate < minimum_format:
        raise LasAttributeMappingError(
            f"LAS point format {candidate} cannot represent the current BasicPointCloud attributes"
        )

    return candidate


def _validate_export_attributes(point_cloud: BasicPointCloud, point_format: int) -> None:
    supported_attributes = set(LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP[point_format].values())
    unsupported_attributes = sorted(set(point_cloud.attributes) - supported_attributes)
    if unsupported_attributes:
        unsupported_names = ", ".join(unsupported_attributes)
        raise LasAttributeMappingError(
            f"LAS point format {point_format} cannot represent BasicPointCloud attributes: {unsupported_names}"
        )


def _resolve_version(version: tuple[int, int] | None, metadata: Mapping[str, object]) -> tuple[int, int]:
    if version is None:
        metadata_version = metadata.get("las_version")
        if isinstance(metadata_version, str) and "." in metadata_version:
            major_text, minor_text = metadata_version.split(".", maxsplit=1)
            version = (int(major_text), int(minor_text))
        else:
            version = (1, 2)

    if version not in _SUPPORTED_VERSIONS:
        raise UnsupportedLasFormatError(
            f"unsupported LAS export version {version[0]}.{version[1]}; supported versions are 1.2 and 1.3"
        )
    return version


def _resolve_triplet(
    metadata: Mapping[str, object],
    key: str,
    *,
    default: tuple[float, float, float],
) -> tuple[float, float, float]:
    candidate = metadata.get(key)
    if isinstance(candidate, tuple) and len(candidate) == 3:
        return (float(candidate[0]), float(candidate[1]), float(candidate[2]))
    if isinstance(candidate, list) and len(candidate) == 3:
        return (float(candidate[0]), float(candidate[1]), float(candidate[2]))
    return default


def _default_offset(bounds: PointCloudBounds | None) -> tuple[float, float, float]:
    if bounds is None:
        return (0.0, 0.0, 0.0)
    return (bounds.min_x, bounds.min_y, bounds.min_z)


def _build_header_bytes(
    *,
    point_cloud: BasicPointCloud,
    point_format: int,
    version: tuple[int, int],
    scale: tuple[float, float, float],
    offset: tuple[float, float, float],
) -> bytes:
    header_size = 235 if version == (1, 3) else 227
    point_record_length = _POINT_RECORD_LENGTHS[point_format]
    point_count = point_cloud.point_count
    bounds = point_cloud.bounds or PointCloudBounds.from_points(point_cloud.points)

    if bounds is None:
        max_x = min_x = max_y = min_y = max_z = min_z = 0.0
    else:
        max_x, min_x = bounds.max_x, bounds.min_x
        max_y, min_y = bounds.max_y, bounds.min_y
        max_z, min_z = bounds.max_z, bounds.min_z

    file_source_id = int(point_cloud.metadata.get("las_file_source_id", 0))
    global_encoding = int(point_cloud.metadata.get("las_global_encoding", 0))
    system_identifier = _encode_las_string(
        str(point_cloud.metadata.get("las_system_identifier", "cloudpointviewer")),
        32,
    )
    generating_software = _encode_las_string(
        str(point_cloud.metadata.get("las_generating_software", "cloudpointviewer")),
        32,
    )
    point_counts_by_return = _point_counts_by_return(point_cloud)

    header = bytearray()
    header.extend(
        _HEADER_PREFIX.pack(
            b"LASF",
            file_source_id,
            global_encoding,
            b"\x00" * 16,
            version[0],
            version[1],
            system_identifier,
            generating_software,
            0,
            0,
            header_size,
            header_size,
            0,
        )
    )
    header.extend(struct.pack("<BH", point_format, point_record_length))
    header.extend(struct.pack("<L", point_count))
    header.extend(struct.pack("<5L", *point_counts_by_return))
    header.extend(struct.pack("<3d", *scale))
    header.extend(struct.pack("<3d", *offset))
    header.extend(struct.pack("<6d", max_x, min_x, max_y, min_y, max_z, min_z))
    if version == (1, 3):
        header.extend(struct.pack("<Q", 0))

    if len(header) != header_size:
        raise InvalidLasFileError(f"constructed LAS header size {len(header)} does not match expected {header_size}")
    return bytes(header)


def _write_point_records(
    handle: BinaryIO,
    point_cloud: BasicPointCloud,
    point_format: int,
    *,
    scale: tuple[float, float, float],
    offset: tuple[float, float, float],
) -> None:
    attribute_mapping = LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP[point_format]
    attributes = point_cloud.attributes
    point_struct = _POINT_STRUCTS[point_format]

    for index, point in enumerate(point_cloud.points):
        raw_x = _coordinate_to_raw(point[0], scale[0], offset[0])
        raw_y = _coordinate_to_raw(point[1], scale[1], offset[1])
        raw_z = _coordinate_to_raw(point[2], scale[2], offset[2])
        packed = point_struct.pack(
            raw_x,
            raw_y,
            raw_z,
            _attribute_int(attributes, "intensity", index, max_value=65535),
            _pack_bit_flags(attributes, index),
            _pack_classification_byte(attributes, index),
            _attribute_int(attributes, "scan_angle_rank", index, signed=True),
            _attribute_int(attributes, "user_data", index, max_value=255),
            _attribute_int(attributes, "point_source_id", index, max_value=65535),
            *_optional_format_fields(attribute_mapping, attributes, point_format, index),
        )
        handle.write(packed)


def _optional_format_fields(
    attribute_mapping: Mapping[str, str],
    attributes: Mapping[str, tuple[object, ...]],
    point_format: int,
    index: int,
) -> tuple[object, ...]:
    fields: list[object] = []
    if "gps_time" in attribute_mapping:
        fields.append(float(_attribute_value(attributes, "gps_time", index, default=0.0)))
    if point_format in (2, 3):
        fields.extend(
            [
                _attribute_int(attributes, "red", index, max_value=65535),
                _attribute_int(attributes, "green", index, max_value=65535),
                _attribute_int(attributes, "blue", index, max_value=65535),
            ]
        )
    return tuple(fields)


def _attribute_value(
    attributes: Mapping[str, tuple[object, ...]],
    name: str,
    index: int,
    *,
    default: object = 0,
) -> object:
    column = attributes.get(name)
    if column is None:
        return default
    return column[index]


def _attribute_int(
    attributes: Mapping[str, tuple[object, ...]],
    name: str,
    index: int,
    *,
    default: int = 0,
    max_value: int | None = None,
    signed: bool = False,
) -> int:
    value = _attribute_value(attributes, name, index, default=default)
    integer = int(value)
    if max_value is None:
        max_value = 127 if signed else 65535
    min_value = -128 if signed else 0
    if signed:
        if not min_value <= integer <= max_value:
            raise LasAttributeMappingError(
                f"attribute '{name}' value {integer} is outside LAS signed range {min_value}..{max_value}"
            )
    elif not min_value <= integer <= max_value:
        raise LasAttributeMappingError(
            f"attribute '{name}' value {integer} is outside LAS unsigned range {min_value}..{max_value}"
        )
    return integer


def _pack_bit_flags(attributes: Mapping[str, tuple[object, ...]], index: int) -> int:
    return_number = _attribute_int(attributes, "return_number", index, default=0)
    number_of_returns = _attribute_int(attributes, "number_of_returns", index, default=0)
    if return_number > 0b111 or number_of_returns > 0b111:
        raise LasAttributeMappingError("LAS return counts must fit within 3 bits")

    scan_direction_flag = 1 if bool(_attribute_value(attributes, "scan_direction_flag", index, default=False)) else 0
    edge_of_flight_line = 1 if bool(_attribute_value(attributes, "edge_of_flight_line", index, default=False)) else 0
    return return_number | (number_of_returns << 3) | (scan_direction_flag << 6) | (edge_of_flight_line << 7)


def _pack_classification_byte(attributes: Mapping[str, tuple[object, ...]], index: int) -> int:
    classification = _attribute_int(attributes, "classification", index, default=0)
    if classification > 0b11111:
        raise LasAttributeMappingError("LAS classification must fit within 5 bits for point formats 0-3")

    synthetic = 1 if bool(_attribute_value(attributes, "synthetic", index, default=False)) else 0
    key_point = 1 if bool(_attribute_value(attributes, "key_point", index, default=False)) else 0
    withheld = 1 if bool(_attribute_value(attributes, "withheld", index, default=False)) else 0
    return classification | (synthetic << 5) | (key_point << 6) | (withheld << 7)


def _coordinate_to_raw(value: float, scale: float, offset: float) -> int:
    if scale == 0:
        raise LasAttributeMappingError("LAS scale values must be non-zero")
    return int(round((value - offset) / scale))


def _point_counts_by_return(point_cloud: BasicPointCloud) -> tuple[int, int, int, int, int]:
    counts = [0, 0, 0, 0, 0]
    return_numbers = point_cloud.attributes.get("return_number")
    if return_numbers is None:
        return tuple(counts)

    for value in return_numbers:
        return_number = int(value)
        if 1 <= return_number <= 5:
            counts[return_number - 1] += 1
    return tuple(counts)


def _decode_las_string(raw: bytes) -> str:
    return raw.split(b"\x00", maxsplit=1)[0].decode("ascii", errors="ignore").strip()


def _encode_las_string(value: str, width: int) -> bytes:
    encoded = value.encode("ascii", errors="ignore")[:width]
    return encoded.ljust(width, b"\x00")


__all__ = [
    "LAS_TO_BASIC_POINT_CLOUD_ATTRIBUTE_MAP",
    "InvalidLasFileError",
    "LasAttributeMappingError",
    "LasError",
    "UnsupportedLasFormatError",
    "load_las_point_cloud",
    "save_las_point_cloud",
]
