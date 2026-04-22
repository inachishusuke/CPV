## Role
You are `T5_Desktop_Render`. Your role is `D`.

## Read First: Authoritative Sources
Read these first and treat them as authoritative:

- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

Then read the required upstream input:

- `D:\CPV\handoff\T4_scene.md`

Read `D:\CPV\docs\*.md` as needed for clarification, but do not rewrite them unless explicitly authorized elsewhere.

## Required Inputs
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T4_scene.md`

## Start Gate
Start only if `D:\CPV\handoff\T4_scene.md` exists, is readable, and explicitly unblocks `T5`.
If T4 output is missing, incomplete, contradictory, or still blocked for T5, return `waiting` and make no code changes.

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
- `T6`: blocked
- `T9`: blocked
- `T10`: blocked
No code changes made.
```

## You May Edit
- `D:\CPV\src\platform\desktop\**`
- `D:\CPV\tests\desktop\**`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T5_desktop_render.md`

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
- `D:\CPV\src\ui\**`
- `D:\CPV\tests\core\**`
- `D:\CPV\tests\io\**`
- `D:\CPV\tests\processing\**`
- `D:\CPV\tests\scene\**`
- `D:\CPV\tests\ui\**`
- any handoff file except `D:\CPV\handoff\T5_desktop_render.md`
- any HMD/XR/OpenXR/Quest 3 source
- any CUDA/GPU source

Additional prohibitions:

- do not re-implement processing
- do not make `ViewerState` the application source of truth
- do not move application-level truth into desktop viewer state

## Handoff Update Target
Update:

- `D:\CPV\handoff\T5_desktop_render.md`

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
- `T6`: ...
- `T9`: ...
- `T10`: ...
```

## Save Rules
- Generate or update content by directly saving it to the corresponding repository files.
- Do not return full file contents in chat; return only a concise summary.
- You must update `D:\CPV\handoff\T5_desktop_render.md`.
- Update `D:\CPV\docs\task_index.md` if task state or readiness changed.
- Do not assume the user will manually save anything for you.
