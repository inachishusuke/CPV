# Run Order

Use `D:\CPV\doc\chat_prompts` as the authoritative prompt directory.
Implementation paths referenced by the prompt set are limited to:

- `D:\CPV\src\core\...`
- `D:\CPV\src\io\...`
- `D:\CPV\src\processing\...`
- `D:\CPV\src\scene\...`
- `D:\CPV\src\platform\desktop\...`
- `D:\CPV\src\ui\...`
- `D:\CPV\tests\core\...`
- `D:\CPV\tests\io\...`
- `D:\CPV\tests\processing\...`
- `D:\CPV\tests\scene\...`
- `D:\CPV\tests\desktop\...`
- `D:\CPV\tests\ui\...`

Do not use `src\renderer\...`, `src\viewer\...`, `tests\renderer\...`, `tests\viewer\...`, `src\contracts\...`, or `tests\contracts\...` as authoritative task paths.

| Chat | Role | Required handoff before start | Next candidate | Minimal launch message |
| --- | --- | --- | --- | --- |
| `T1_Contract_Freeze` | A | none beyond supervisory docs | `T1_Review`, `T2_Core_Foundation` | `Read your prompt file, verify start gate, and proceed only if unblocked.` |
| `T1_Review` | A review support | `T1_contract_freeze.md` as review target context | `T2_Core_Foundation` | `Read your prompt file, review only, save findings to T1_review.md, and proceed only if unblocked.` |
| `T2_Core_Foundation` | B | `T1_contract_freeze.md` | `T3_LAS_IO` | `Read your prompt file, verify T1 unblocks T2, and proceed only if unblocked.` |
| `T3_LAS_IO` | B | `T1_contract_freeze.md`, `T2_core_foundation.md` | `T4_Scene` | `Read your prompt file, verify T1 and T2 unblock T3, and proceed only if unblocked.` |
| `T4_Scene` | D | `T1_contract_freeze.md`, `T2_core_foundation.md`, `T3_io_las.md` | `T5_Desktop_Render`, `T7_Processing` | `Read your prompt file, verify T1/T2/T3 unblock T4, and proceed only if unblocked.` |
| `T5_Desktop_Render` | D | `T4_scene.md` | `T6_UI_Shell` | `Read your prompt file, verify T4 unblocks T5, and proceed only if unblocked.` |
| `T6_UI_Shell` | E | `T1_contract_freeze.md`, `T2_core_foundation.md`, `T3_io_las.md`, `T4_scene.md`, `T5_desktop_render.md` | `T7_Processing` | `Read your prompt file, verify upstream handoffs unblock T6, and proceed only if unblocked.` |
| `T7_Processing` | C | `T1_contract_freeze.md`, `T2_core_foundation.md`, `T4_scene.md`, `T6_ui_shell.md` | `T8_Scene_Integration` | `Read your prompt file, verify upstream handoffs unblock T7, and proceed only if unblocked.` |
| `T8_Scene_Integration` | C + D integration | `T3_io_las.md`, `T4_scene.md`, `T7_processing.md` | `T9_UI_Desktop_Integration` | `Read your prompt file, verify T3/T4/T7 unblock T8, and proceed only if unblocked.` |
| `T9_UI_Desktop_Integration` | D + E integration | `T3_io_las.md`, `T5_desktop_render.md`, `T6_ui_shell.md`, `T7_processing.md`, `T8_scene_integration.md` | `T10_Stabilization` | `Read your prompt file, verify upstream handoffs unblock T9, and proceed only if unblocked.` |
| `T10_Stabilization` | E | `T3_io_las.md`, `T5_desktop_render.md`, `T6_ui_shell.md`, `T7_processing.md`, `T8_scene_integration.md`, `T9_ui_desktop_integration.md` | final review / closeout | `Read your prompt file, verify upstream handoffs unblock T10, and proceed only if unblocked.` |

## If `waiting` Is Returned
1. Read the reported blocker exactly as written.
2. Check whether the missing or blocked handoff actually exists and explicitly unblocks the task.
3. If the blocker is upstream work, run or resume the upstream task first.
4. If the blocker is a contract contradiction, resolve it in the relevant supervisory doc or handoff before retrying.
5. Retry the blocked chat with the same minimal launch message only after the blocker is cleared.
