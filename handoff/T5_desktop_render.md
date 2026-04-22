# T5 Desktop Render Handoff

## Status
`completed`

## Task Identity
- Task: `T5_desktop_render`
- Primary role: `D`

## Authoritative References
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

## Required Inputs
- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- [handoff/T4_scene.md](/D:/CPV/handoff/T4_scene.md)

## Mission
Implement desktop renderer behavior that consumes scene content without redefining ownership.

## Start Gate
This task may start only when all required inputs are present, readable, and explicitly sufficient to unblock T5.
If any required input is missing, incomplete, contradictory, or still marked as blocked for T5, return `waiting` and make no code changes.

## Completion Checklist
- [x] Desktop renderer consumes `RenderScene`
- [x] Renderer uses view options without mutating scene ownership
- [x] Renderer does not re-implement processing
- [x] No HMD/XR/OpenXR/Quest 3 source added
- [x] Downstream unblock statements written explicitly

## Delivered Artifacts
- `D:\CPV\src\platform\desktop\__init__.py`
- `D:\CPV\src\platform\desktop\renderer.py`
- `D:\CPV\src\platform\desktop\viewer_state.py`
- `D:\CPV\tests\desktop\test_desktop_renderer.py`
- `D:\CPV\docs\task_index.md`

## Decisions Fixed By T5
- `DesktopRenderer` consumes `PointCloudRenderScene` as the canonical renderable scene input from `T4`.
- `DesktopRenderer` consumes `PointCloudRenderScene` directly and does not reconstruct scene content from `BasicPointCloud`, processing payloads, or viewer-local state.
- `DesktopViewerState` is the concrete desktop-transient `ViewerState` and keeps only focus, pan, zoom, and viewport fields.
- Desktop rendering consumes `RenderViewOptions` separately from scene ownership; `coloring_mode`, `point_size`, and desktop overlay toggles affect frame generation without mutating `PointCloudRenderScene` or being stored in `DesktopViewerState`.
- The desktop renderer does not perform LAS parsing, decimation, ROI, or other processing-stage transformations; it only projects scene-owned points, resolves display colors, and emits desktop frame data.
- Renderer output is represented by `DesktopRenderFrame`, `RenderedPoint`, and optional `ScreenSpaceBoundsOverlay` for display consumption.

## Open Questions
- Exact UI event wiring for mutating `DesktopViewerState` snapshots remains owned by `T6`.
- Exact scene-integration behavior for processed display outputs remains owned by `T8`.

## Known Limitations
- The desktop renderer currently uses a simple orthographic projection model suitable for MVP integration tests, not a backend-specific GPU pipeline.
- Coloring behavior is limited to the scene-exposed modes from `T4`: RGB, intensity grayscale, and Z-based gradient coloring.
- Overlay support is currently limited to an optional screen-space bounds rectangle driven by `RenderViewOptions.toggles["show_bounds"]`.
- Boundary protection is currently enforced through desktop-layer tests and typing discipline rather than a separate renderer backend abstraction.

## Downstream Unblock Statement
- `T6`: unblocked; UI may integrate `DesktopRenderer`, `DesktopViewerState`, and `RenderViewOptions` without moving application truth into viewer state.
- `T9`: blocked on `T6`, `T7`, and `T8`; later desktop/UI integration should keep scene ownership in `PointCloudRenderScene` and use renderer outputs as display artifacts only.
- `T10`: blocked on `T6`, `T7`, `T8`, and `T9`.

## If Returning Waiting
- Status: `waiting`
- Blocked by:
- Unblock condition:
- No code changes made.
