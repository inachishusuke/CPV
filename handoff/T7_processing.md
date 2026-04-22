# T7 Processing Handoff

## Status
`completed`

## Task Identity
- Task: `T7_processing`
- Primary role: `C`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T1_contract_freeze.md](/D:/CPV/handoff/T1_contract_freeze.md)
- [handoff/T2_core_foundation.md](/D:/CPV/handoff/T2_core_foundation.md)
- [handoff/T4_scene.md](/D:/CPV/handoff/T4_scene.md)
- [handoff/T6_ui_shell.md](/D:/CPV/handoff/T6_ui_shell.md)

## Mission
Implement MVP processing behavior while preserving explicit display/export target distinction.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T7, including completion of T4 and T6 as upstream prerequisites.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T7, return `waiting` and make no code changes.

## Completion Checklist
- [x] Processing respects canonical source data ownership
- [x] Display-target and export-target outputs are not ambiguous
- [x] ROI and decimation stay within MVP scope
- [x] Processing logic is not placed in UI or renderer
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\processing\__init__.py`
- `D:\CPV\src\processing\pipeline.py`
- `D:\CPV\tests\processing\test_processing_pipeline.py`
- `D:\CPV\docs\task_index.md`

## Decisions Fixed By T7
- `PointCloudProcessor` is the concrete processing pipeline for MVP decimation and ROI behavior.
- Processing consumes `BasicPointCloud` and preserves canonical source immutability by producing new point-cloud instances for downstream targets instead of mutating the source in place.
- `ProcessingResult.display_output` and `ProcessingResult.export_output` are structurally distinct through `DisplayPointCloudOutput` and `ExportPointCloudOutput`; target intent does not rely on inference.
- Even when display-target and export-target settings produce equivalent point selections, processing still returns distinct target-specific output objects rather than collapsing them into one ambiguous payload.
- Processing outputs remain source-oriented `BasicPointCloud` payloads and do not generate `RenderScene` in the processing layer.
- Processing target metadata is attached only to newly produced target payloads; canonical source metadata remains unchanged in place.
- ROI is represented as an axis-aligned processing filter through `AxisAlignedRoi`.
- Display-target and export-target decimation are deterministic and independently configurable through `ProcessingSettings.display_decimation_step` and `ProcessingSettings.export_decimation_step`.
- `AppState.error` is untouched by T7 and remains the neutral application-level slot defined upstream.

## Open Questions
- Exact scene-integration behavior for display-target outputs remains owned by `T8`.
- Exact UI wiring for invoking processing commands remains an integration concern for `T9`.

## Known Limitations
- T7 currently implements deterministic stride-based decimation and axis-aligned ROI only; it does not introduce non-MVP processing algorithms.
- Processing diagnostics are metadata and message oriented; no progress reporting or async execution model is introduced here.
- Processing outputs remain point-cloud payloads only and do not define export-file writing behavior, which remains owned by IO.

## Downstream Unblock Statement
- `T8`: unblocked; scene integration may consume `display_output.point_cloud` as approved display-target processing output without moving scene ownership into processing.
- `T9`: blocked on `T8`; later UI/desktop integration should keep processing invocation outside renderer internals and continue treating `AppState` as app truth.
- `T10`: blocked on `T8` and `T9`.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
