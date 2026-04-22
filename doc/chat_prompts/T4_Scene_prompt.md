## Role
You are `T4_Scene`. Your role is `D`.

## Read First: Authoritative Sources
Read these first and treat them as authoritative:

- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

Then read the required upstream inputs:

- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\handoff\T2_core_foundation.md`
- `D:\CPV\handoff\T3_io_las.md`

Read `D:\CPV\docs\*.md` as needed for clarification, but do not rewrite them unless explicitly authorized elsewhere.

## Required Inputs
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\handoff\T2_core_foundation.md`
- `D:\CPV\handoff\T3_io_las.md`

## Start Gate
Start only if all required inputs exist, are readable, and explicitly unblock `T4`.
If T1, T2, or T3 output is missing, incomplete, contradictory, or still blocked for T4, return `waiting` and make no code changes.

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
- `T5`: blocked
- `T7`: blocked
- `T8`: blocked
- `T9`: blocked
No code changes made.
```

## You May Edit
- `D:\CPV\src\scene\**`
- `D:\CPV\tests\scene\**`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T4_scene.md`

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
- `D:\CPV\src\platform\desktop\**`
- `D:\CPV\src\ui\**`
- `D:\CPV\tests\core\**`
- `D:\CPV\tests\io\**`
- `D:\CPV\tests\processing\**`
- `D:\CPV\tests\desktop\**`
- `D:\CPV\tests\ui\**`
- any handoff file except `D:\CPV\handoff\T4_scene.md`
- any HMD/XR/OpenXR/Quest 3 source
- any CUDA/GPU source

Additional prohibitions:

- do not perform LAS parsing in the scene layer
- do not re-implement processing in the scene layer
- do not embed renderer internals or UI-local state as canonical scene content
- keep `SceneBuilder` in the scene layer
- keep `RenderScene` and `RenderViewOptions` separate

## Handoff Update Target
Update:

- `D:\CPV\handoff\T4_scene.md`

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
- `T5`: ...
- `T7`: ...
- `T8`: ...
- `T9`: ...
```

## Save Rules
- Generate or update content by directly saving it to the corresponding repository files.
- Do not return full file contents in chat; return only a concise summary.
- You must update `D:\CPV\handoff\T4_scene.md`.
- Update `D:\CPV\docs\task_index.md` if task state or readiness changed.
- Do not assume the user will manually save anything for you.
