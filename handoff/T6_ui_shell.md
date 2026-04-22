# T6 UI Shell Handoff

## Status
`completed`

## Task Identity
- Task: `T6_ui_shell`
- Primary role: `E`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T1_contract_freeze.md](/D:/CPV/handoff/T1_contract_freeze.md)
- [handoff/T2_core_foundation.md](/D:/CPV/handoff/T2_core_foundation.md)
- [handoff/T3_io_las.md](/D:/CPV/handoff/T3_io_las.md)
- [handoff/T4_scene.md](/D:/CPV/handoff/T4_scene.md)
- [handoff/T5_desktop_render.md](/D:/CPV/handoff/T5_desktop_render.md)

## Mission
Create the desktop UI shell and application-level coordination surface for MVP workflows.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T6, including completion of T3, T4, and T5 as upstream prerequisites.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T6, return `waiting` and make no code changes.

## Completion Checklist
- [x] UI shell respects `AppState` ownership
- [x] `ViewerState` remains transient and desktop-view-only
- [x] UI does not embed processing logic
- [x] No out-of-scope feature surfaces added
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\ui\__init__.py`
- `D:\CPV\src\ui\shell.py`
- `D:\CPV\tests\ui\test_ui_shell.py`

## Decisions Fixed By T6
- `DesktopUiShell` is the application-level coordination surface for MVP desktop workflows.
- The UI shell integrates `load_las_point_cloud`, `build_render_scene`, `DesktopRenderer`, and `DesktopViewerState` by orchestration only; it does not absorb ownership from IO, scene, or desktop-render modules.
- `AppState` remains the application-level source of truth for the active point cloud, active render scene, workflow settings, status, and error.
- `DesktopViewerState` remains transient and desktop-view-only; the UI shell updates it separately for focus, pan, zoom, and viewport changes.
- `RenderViewOptions` remains separate from scene content and is updated in the UI shell without mutating `PointCloudRenderScene`.
- The UI shell accepts a prebuilt `PointCloudRenderScene` through `set_active_render_scene(...)` so downstream scene/processing integration can hand UI a canonical scene without embedding renderer internals in the UI layer.
- The UI shell does not call the processing layer directly, does not embed renderer internals, and does not expose HMD/XR/CUDA settings.
- `AppState.error` remains neutral; load and save failures are stored as the raised exception object without narrowing the application-level error slot.

## Open Questions
- Exact processing action wiring and command surfaces remain owned by `T7` and later integration work.
- Exact end-to-end desktop composition across UI shell, processed scene integration, and renderer output remains owned by `T9`.

## Known Limitations
- The UI shell currently coordinates LAS loading, source save, scene activation, view-option updates, and desktop rerendering only; it does not expose processing workflows.
- UI output is represented as `UiShellSnapshot`, which is a backend-neutral coordination snapshot rather than a concrete widget toolkit implementation.
- Error handling is currently synchronous around file load, scene activation, save, and rerender operations.

## Downstream Unblock Statement
- `T7`: unblocked; processing may integrate with the UI shell by producing explicit target outputs without moving processing logic into the UI layer.
- `T9`: blocked on `T7` and `T8`; later UI/desktop integration should hand the UI shell canonical scene content and keep renderer outputs as display artifacts only.
- `T10`: blocked on `T7`, `T8`, and `T9`.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
