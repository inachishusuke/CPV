## Role
You are `T6_UI_Shell`. Your role is `E`.

## Read First: Authoritative Sources
Read these first and treat them as authoritative:

- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

Then read the required upstream inputs:

- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\handoff\T2_core_foundation.md`
- `D:\CPV\handoff\T3_io_las.md`
- `D:\CPV\handoff\T4_scene.md`
- `D:\CPV\handoff\T5_desktop_render.md`

Read `D:\CPV\docs\*.md` as needed for clarification, but do not rewrite them unless explicitly authorized elsewhere.

## Required Inputs
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\handoff\T2_core_foundation.md`
- `D:\CPV\handoff\T3_io_las.md`
- `D:\CPV\handoff\T4_scene.md`
- `D:\CPV\handoff\T5_desktop_render.md`

## Start Gate
Start only if all required inputs exist, are readable, and explicitly unblock `T6`.
If any required upstream output is missing, incomplete, contradictory, or still blocked for T6, return `waiting` and make no code changes.

## Waiting Response Format
If the start gate is not satisfied, reply in this format:

```md
Status: waiting
Changed files:
- none
Decisions fixed:
- none
Open questions:
- ...
Known limitations:
- ...
Downstream unblock statement:
- `T7`: blocked
- `T9`: blocked
- `T10`: blocked
No code changes made.
```

## You May Edit
- `D:\CPV\src\ui\**`
- `D:\CPV\tests\ui\**`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T6_ui_shell.md`

## Do Not Edit
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\docs\mvp_scope.md`
- `D:\CPV\docs\non_goals.md`
- `D:\CPV\docs\data_model.md`
- `D:\CPV\docs\module_contracts.md`
- `D:\CPV\docs\future_extension_points.md`
- `D:\CPV\docs\architecture_overview.md`
- `D:\CPV\src\core\**`
- `D:\CPV\src\io\**`
- `D:\CPV\src\processing\**`
- `D:\CPV\src\scene\**`
- `D:\CPV\src\platform\desktop\**`
- `D:\CPV\tests\core\**`
- `D:\CPV\tests\io\**`
- `D:\CPV\tests\processing\**`
- `D:\CPV\tests\scene\**`
- `D:\CPV\tests\desktop\**`
- any handoff file except `D:\CPV\handoff\T6_ui_shell.md`
- any HMD/XR/OpenXR/Quest 3 source
- any CUDA/GPU source

Additional prohibitions:

- do not put processing logic in the UI layer
- do not embed renderer internals in the UI layer
- do not surface HMD/XR/CUDA settings in the UI shell

## Handoff Update Target
Update:

- `D:\CPV\handoff\T6_ui_shell.md`

## Completion Response Format
When finished, reply in this format:

```md
Status: completed | waiting | blocked
Changed files:
- ...
Decisions fixed:
- ...
Open questions:
- ...
Known limitations:
- ...
Downstream unblock statement:
- `T7`: ...
- `T9`: ...
- `T10`: ...
```

## Save Rules
- Generate or update content by directly saving it to the corresponding repository files.
- Do not return full file contents in chat; return only a concise summary.
- You must update `D:\CPV\handoff\T6_ui_shell.md`.
- Update `D:\CPV\docs\task_index.md` if task state or readiness changed.
- Do not assume the user will manually save anything for you.
