# T4 Scene Handoff

## Status
`completed`

## Task Identity
- Task: `T4_scene`
- Primary role: `D`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T1_contract_freeze.md](/D:/CPV/handoff/T1_contract_freeze.md)
- [handoff/T2_core_foundation.md](/D:/CPV/handoff/T2_core_foundation.md)
- [handoff/T3_io_las.md](/D:/CPV/handoff/T3_io_las.md)

## Mission
Define scene-layer construction and renderable scene ownership in implementation.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T4, including completion of T3 as an upstream prerequisite.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T4, return `waiting` and make no code changes.

## Completion Checklist
- [x] `SceneBuilder` is placed in the scene layer
- [x] `RenderScene` remains canonical renderable content
- [x] `RenderViewOptions` remains separate from `RenderScene`
- [x] No desktop-transient state is stored as canonical scene content
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\scene\__init__.py`
- `D:\CPV\src\scene\builder.py`
- `D:\CPV\src\scene\render_scene.py`
- `D:\CPV\tests\scene\test_scene_builder.py`
- `D:\CPV\tests\scene\test_scene_integration.py`

## Decisions Fixed By T4
- `PointCloudSceneBuilder` is the concrete `SceneBuilder` owned by the scene layer.
- The canonical source-oriented input for scene construction is `BasicPointCloud` from T3.
- `PointCloudRenderScene` is the concrete canonical renderable scene content for point-cloud scenes.
- `RenderViewOptions` remains separate from scene content; no view configuration fields are stored in `PointCloudRenderScene`.
- Scene construction derives renderer-facing point positions, Z values, optional intensity values, and optional RGB tuples from `BasicPointCloud` without performing LAS parsing.
- Scene-layer code does not import concrete processing payload types; any integration helpers consume display-target payloads structurally and still require `BasicPointCloud` as the source-oriented carrier.
- Scene content stores derived render data plus copied metadata snapshots; it does not move source ownership away from `BasicPointCloud` by storing the source object itself as scene truth.
- Scene construction does not perform decimation, ROI, or other processing logic; it only assembles scene-owned render content from upstream canonical inputs.

## Open Questions
- Exact desktop-renderer consumption details remain owned by `T5`.
- How display-target processing outputs will feed scene construction remains an integration concern for `T8`.

## Known Limitations
- T4 currently defines point-cloud scene content only; it does not add non-MVP scene types or renderer backend specifics.
- Incomplete RGB columns are ignored for RGB coloring availability rather than repaired in the scene layer.
- Scene metadata is a copied snapshot intended for downstream consumption, not a replacement for upstream canonical source ownership.
- Integration helpers may attach display/diagnostic metadata when upstream payloads provide it, but they do not make processing outputs the canonical scene input.

## Downstream Unblock Statement
- `T5`: unblocked; desktop rendering may consume `PointCloudRenderScene` as canonical renderable content.
- `T7`: still blocked on `T6`; processing should preserve the T4 scene contract and avoid moving scene ownership into processing.
- `T8`: blocked on `T7`; later integration should feed scene building with approved display-target inputs without reassigning source ownership.
- `T9`: blocked on `T5`, `T6`, `T7`, and `T8`.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
