# T8 Scene Integration Handoff

## Status
`completed`

## Task Identity
- Task: `T8_scene_integration`
- Primary role: `C + D integration`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T3_io_las.md](/D:/CPV/handoff/T3_io_las.md)
- [handoff/T4_scene.md](/D:/CPV/handoff/T4_scene.md)
- [handoff/T7_processing.md](/D:/CPV/handoff/T7_processing.md)

## Mission
Connect LAS-driven source/processing outputs into scene construction while preserving ownership boundaries.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T8.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T8, return `waiting` and make no code changes.

## Completion Checklist
- [x] Scene integration uses upstream outputs without redefining contracts
- [x] `SceneBuilder` remains scene-owned
- [x] Processing outputs are consumed with explicit target awareness
- [x] No renderer or UI policy is embedded into integration improperly
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\scene\builder.py`
- `D:\CPV\src\scene\__init__.py`
- `D:\CPV\tests\scene\test_scene_integration.py`
- `D:\CPV\docs\task_index.md`

## Decisions Fixed By T8
- Scene integration is performed in the scene layer through `PointCloudSceneBuilder` and thin scene-owned adapter functions.
- `build_render_scene_from_display_output` consumes display-target payloads structurally and delegates actual scene construction to `PointCloudSceneBuilder`, while rejecting point clouds explicitly marked as non-display targets.
- `build_render_scene_from_processing_result` requires explicit display-target awareness by consuming `processing_result.display_output` only and rejecting non-display target payloads before scene construction.
- Processing responsibility remains in `src/processing`; T8 does not perform decimation, ROI filtering, or target selection logic beyond validating and consuming the display-target output chosen upstream.
- `RenderScene` and `RenderViewOptions` remain separate; no renderer, UI, HMD, or CUDA concerns are introduced into scene integration.
- Integration metadata is attached as scene metadata to preserve provenance without moving source or processing ownership into the scene model.

## Open Questions
- Exact desktop/UI composition using integrated scenes remains owned by `T9`.
- Any future support for multiple scene-source variants beyond display-target point clouds would require an approved contract change.

## Known Limitations
- T8 integrates display-target point-cloud outputs only; it does not integrate export-target outputs into scene construction.
- Integration currently preserves processing diagnostics as scene metadata snapshots rather than introducing richer provenance objects.
- Scene integration assumes the upstream processing layer has already selected the correct display-target output.

## Downstream Unblock Statement
- `T9`: unblocked; UI/desktop integration may consume scenes built from display-target processing outputs while keeping renderer outputs as display artifacts.
- `T10`: blocked on `T9`.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
