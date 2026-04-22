# T3 IO LAS Handoff

## Status
`completed`

## Task Identity
- Task: `T3_io_las`
- Primary role: `B`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T1_contract_freeze.md](/D:/CPV/handoff/T1_contract_freeze.md)
- [handoff/T2_core_foundation.md](/D:/CPV/handoff/T2_core_foundation.md)

## Mission
Implement LAS input/output boundaries for MVP workflows.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T3.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T3, return `waiting` and make no code changes.

## Completion Checklist
- [x] LAS handling aligns with canonical data ownership
- [x] Source data remains represented as `PointCloud`
- [x] Export path does not blur processing target semantics
- [x] No out-of-scope format support added
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\io\__init__.py`
- `D:\CPV\src\io\las.py`
- `D:\CPV\tests\io\test_las.py`
- `D:\CPV\docs\task_index.md`

## Decisions Fixed By T3
- LAS input/output targets `BasicPointCloud` directly; T3 does not introduce a second source-data container.
- Supported LAS subset is explicit: versions `1.2` and `1.3`, point formats `0` through `3`.
- LAS coordinate dimensions `X`, `Y`, and `Z` map to `BasicPointCloud.points`.
- For point formats `0-3`, explicit LAS-dimension-to-attribute mapping is:
  `intensity -> intensity`
  `return_number -> return_number`
  `number_of_returns -> number_of_returns`
  `scan_direction_flag -> scan_direction_flag`
  `edge_of_flight_line -> edge_of_flight_line`
  `classification -> classification`
  `synthetic -> synthetic`
  `key_point -> key_point`
  `withheld -> withheld`
  `scan_angle_rank -> scan_angle_rank`
  `user_data -> user_data`
  `point_source_id -> point_source_id`
  `gps_time -> gps_time` for formats `1` and `3`
  `red -> red`, `green -> green`, `blue -> blue` for formats `2` and `3`
- LAS export rejects `BasicPointCloud.attributes` entries that are not explicitly representable by the selected LAS point format; unsupported attributes are not silently dropped.
- LAS header details needed for round-trip export are stored explicitly in `BasicPointCloud.metadata`, including version, point format, scale, offset, and software identifiers.
- `AppState.error` is untouched by T3 and remains the neutral application-level slot defined by T2.

## Open Questions
- Processing-stage export may later choose which `BasicPointCloud` instance to persist, but that ownership remains outside T3.
- Support for LAS `1.4` and point formats `6-10` remains deferred unless a later approved contract requires it.

## Known Limitations
- T3 supports the MVP LAS subset only: LAS `1.2`/`1.3` with point formats `0-3`.
- Extra bytes beyond the standard size of point formats `0-3` are ignored on load and not preserved on save.
- Export writes only the explicit dimensions represented in `BasicPointCloud`; unsupported LAS features such as waveform data and LAS `1.4` fields are not emitted.

## Downstream Unblock Statement
- `T4`: unblocked; scene work may consume `BasicPointCloud` loaded from LAS without redefining source ownership.
- `T8`: blocked on `T4` and `T7`; later integration should continue treating `BasicPointCloud` as canonical source data and processing outputs as separate contracts.
- `T9`: blocked on `T5`, `T6`, `T7`, and `T8`.
- `T10`: blocked on `T5`, `T6`, `T7`, `T8`, and `T9`.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
