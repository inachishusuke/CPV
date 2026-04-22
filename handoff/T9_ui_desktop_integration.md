# T9 UI Desktop Integration Handoff

## Status
`completed`

## Task Identity
- Task: `T9_ui_desktop_integration`
- Primary role: `D + E integration`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T3_io_las.md](/D:/CPV/handoff/T3_io_las.md)
- [handoff/T5_desktop_render.md](/D:/CPV/handoff/T5_desktop_render.md)
- [handoff/T6_ui_shell.md](/D:/CPV/handoff/T6_ui_shell.md)
- [handoff/T7_processing.md](/D:/CPV/handoff/T7_processing.md)
- [handoff/T8_scene_integration.md](/D:/CPV/handoff/T8_scene_integration.md)

## Mission
Connect the desktop UI shell, processing workflow orchestration, scene integration, and desktop rendering into a usable MVP path without collapsing ownership boundaries.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T9.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T9, return `waiting` and make no code changes.

## Completion Checklist
- [x] `AppState` remains the application source of truth
- [x] `ViewerState` remains limited to desktop-transient state
- [x] UI triggers processing without implementing processing logic
- [x] Renderer continues consuming `RenderScene` only and does not re-implement processing
- [x] Display-target and export-target paths remain explicit and separate
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\ui\shell.py`
- `D:\CPV\tests\ui\test_ui_shell.py`
- `D:\CPV\docs\task_index.md`

## Decisions Fixed By T9
- `DesktopUiShell` now orchestrates processing through `process_point_cloud` and scene integration through `build_render_scene_from_processing_result` rather than embedding processing logic in the UI layer.
- `AppState.active_point_cloud` continues to hold the canonical source `BasicPointCloud`; processing updates only the active render scene and explicit workflow-level references stored under `AppState.workflow_settings` for `processing_result`, `processing_display_output`, `processing_export_output`, and `processing_settings`.
- `DesktopViewerState` remains unchanged and desktop-transient; no processing, source, or export truth is moved into viewer state.
- Export persistence is exposed through explicit source-target and export-target save methods, with separate workflow path tracking for `last_source_save_path` and `last_export_save_path`, avoiding any ambiguous "save current" path that could blur display-target and export-target semantics.
- Desktop rendering continues to consume `PointCloudRenderScene`, `RenderViewOptions`, and `DesktopViewerState` only; T9 does not add processing behavior to renderer code.
- UI snapshots expose explicit processing/export references for composition without redefining shared contracts.

## Open Questions
- Exact concrete widget/toolkit binding for invoking the new shell methods remains an implementation concern for `T10`.
- If later work needs additional export actions beyond LAS re-save, that should stay in explicit target-named orchestration paths.

## Known Limitations
- T9 keeps processing and save orchestration synchronous; it does not add background jobs, progress reporting, or cancellation.
- The UI shell tracks explicit processing/export references in `AppState.workflow_settings` because the frozen `AppState` field set must remain unchanged.
- Export orchestration currently exposes explicit source and export-target LAS save paths only; it does not introduce a display-target export path.
- Verification currently covers focused `tests.ui`, `tests.desktop`, `tests.scene`, and `tests.processing` suites rather than a broader repository-wide test run.

## Downstream Unblock Statement
- `T10`: unblocked; stabilization may now validate the end-to-end MVP flow across LAS load, processing orchestration, scene integration, desktop render, and explicit export paths.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
