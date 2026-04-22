# Preflight Check

## Scope of Audit
Cross-check of authoritative control documents, handoff templates, waiting-style prompts, and prompt run-order guidance before task execution.

## Files Checked
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\docs\mvp_scope.md`
- `D:\CPV\docs\non_goals.md`
- `D:\CPV\docs\data_model.md`
- `D:\CPV\docs\module_contracts.md`
- `D:\CPV\docs\future_extension_points.md`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\docs\architecture_overview.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\handoff\T1_review.md`
- `D:\CPV\handoff\T2_core_foundation.md`
- `D:\CPV\handoff\T3_io_las.md`
- `D:\CPV\handoff\T4_scene.md`
- `D:\CPV\handoff\T5_desktop_render.md`
- `D:\CPV\handoff\T6_ui_shell.md`
- `D:\CPV\handoff\T7_processing.md`
- `D:\CPV\handoff\T8_scene_integration.md`
- `D:\CPV\handoff\T9_ui_desktop_integration.md`
- `D:\CPV\handoff\T10_stabilization.md`
- `D:\CPV\doc\chat_prompts\T1_Contract_Freeze_prompt.md`
- `D:\CPV\doc\chat_prompts\T1_Review_prompt.md`
- `D:\CPV\doc\chat_prompts\T2_Core_Foundation_prompt.md`
- `D:\CPV\doc\chat_prompts\T3_LAS_IO_prompt.md`
- `D:\CPV\doc\chat_prompts\T4_Scene_prompt.md`
- `D:\CPV\doc\chat_prompts\T5_Desktop_Render_prompt.md`
- `D:\CPV\doc\chat_prompts\T6_UI_Shell_prompt.md`
- `D:\CPV\doc\chat_prompts\T7_Processing_prompt.md`
- `D:\CPV\doc\chat_prompts\T8_Scene_Integration_prompt.md`
- `D:\CPV\doc\chat_prompts\T9_UI_Desktop_Integration_prompt.md`
- `D:\CPV\doc\chat_prompts\T10_Stabilization_prompt.md`
- `D:\CPV\doc\chat_prompts\RUN_ORDER.md`
- `D:\CPV\doc\chat_prompts\README.md`
- `D:\CPV\docs\prompts\README.md`

## Passed Checks
- `AGENTS.md` and `doc\role_definition.md` are aligned on canonical design rules, role split, and exclusion of HMD/XR/OpenXR/Quest 3/CUDA source from MVP.
- `docs\data_model.md` and `docs\module_contracts.md` remain aligned on `PointCloud`, `RenderScene`, `RenderViewOptions`, `AppState`, `ViewerState`, and `ProcessingResult` separation.
- `T1_Review` is consistently defined as a read-only reviewer for `src\`, `tests\`, and authoritative `docs\`, with saved output directed to `D:\CPV\handoff\T1_review.md`.
- `D:\CPV\doc\chat_prompts` is consistently marked as the authoritative prompt directory.
- `D:\CPV\docs\prompts` is consistently marked as non-authoritative legacy storage.
- Waiting-style prompts consistently prohibit HMD/XR/OpenXR/Quest 3/CUDA source creation.
- Waiting-style prompts now reference the actual repository implementation layout:
  - `src\core`
  - `src\core\models`
  - `src\io`
  - `src\processing`
  - `src\scene`
  - `src\platform\desktop`
  - `src\ui`
  - `tests\core`
  - `tests\io`
  - `tests\processing`
  - `tests\scene`
  - `tests\desktop`
  - `tests\ui`
- No authoritative waiting-style prompt currently relies on deprecated task paths such as `src\contracts`, `tests\contracts`, `src\renderer`, `src\viewer`, `tests\renderer`, or `tests\viewer`.
- Task start gates for `T4`, `T6`, and `T7` are aligned with their corrected upstream handoff requirements.
- Direct dependency statements are now aligned across `docs\task_index.md`, the corrected handoff templates, and `D:\CPV\doc\chat_prompts\RUN_ORDER.md` for the chain `T1 -> T2 -> T3 -> T4 -> T5 -> T6 -> T7 -> T8 -> T9 -> T10`.

## Blocking Contradictions
- None at the time of this check.

## Non-Blocking Inconsistencies
- Some prompt completion templates still mention broader downstream unblock summaries than the latest direct dependency chain. These do not currently override start gates, but they add operational ambiguity.
- `D:\CPV\doc\chat_prompts\RUN_ORDER.md` is intentionally compact and does not restate every secondary downstream dependency; this is acceptable but should continue to mirror the latest task chain.
- `D:\CPV\doc\chat_prompts\T10_Stabilization_prompt.md` allows "minimum necessary bug-fix files" by judgment, which is acceptable but requires disciplined scope control at execution time.

## Ready for T1 Execution: yes/no
`yes`

## Required Fixes Before Execution, If Any
- None required before `T1` execution based on this audit.
