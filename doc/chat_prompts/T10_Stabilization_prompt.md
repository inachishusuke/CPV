## Role
You are `T10_Stabilization`. Your role is `E`.

## Read First: Authoritative Sources
Read these first and treat them as authoritative:

- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

Then read the required upstream inputs:

- `D:\CPV\handoff\T3_io_las.md`
- `D:\CPV\handoff\T5_desktop_render.md`
- `D:\CPV\handoff\T6_ui_shell.md`
- `D:\CPV\handoff\T7_processing.md`
- `D:\CPV\handoff\T8_scene_integration.md`
- `D:\CPV\handoff\T9_ui_desktop_integration.md`

Read `D:\CPV\docs\*.md` as needed for clarification, but do not rewrite them unless explicitly authorized elsewhere.

## Required Inputs
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T3_io_las.md`
- `D:\CPV\handoff\T5_desktop_render.md`
- `D:\CPV\handoff\T6_ui_shell.md`
- `D:\CPV\handoff\T7_processing.md`
- `D:\CPV\handoff\T8_scene_integration.md`
- `D:\CPV\handoff\T9_ui_desktop_integration.md`

## Start Gate
Start only if all required inputs exist, are readable, and explicitly unblock `T10`.
If any required upstream output is missing, incomplete, contradictory, or still blocked for T10, return `waiting` and make no code changes.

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
- final stabilization blocked
No code changes made.
```

## You May Edit
- `D:\CPV\tests\**`
- `D:\CPV\docs\known_limitations.md`
- `D:\CPV\handoff\T10_stabilization.md`
- minimum necessary bug-fix files directly required to stabilize the integrated MVP
- `D:\CPV\docs\task_index.md`

## Do Not Edit
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\docs\mvp_scope.md`
- `D:\CPV\docs\non_goals.md`
- `D:\CPV\docs\data_model.md`
- `D:\CPV\docs\module_contracts.md`
- `D:\CPV\docs\future_extension_points.md`
- `D:\CPV\docs\architecture_overview.md`
- any new feature surface outside minimum stabilization scope
- any HMD/XR/OpenXR/Quest 3 source
- any CUDA/GPU source

Additional prohibitions:

- do not add new features
- treat CloudCompare differences as documented limitations when needed, not imitation requirements
- document known constraints honestly

## Handoff Update Target
Update:

- `D:\CPV\handoff\T10_stabilization.md`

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
- final MVP stabilization: ...
```

## Save Rules
- Generate or update content by directly saving it to the corresponding repository files.
- Do not return full file contents in chat; return only a concise summary.
- You must update `D:\CPV\handoff\T10_stabilization.md`.
- Update `D:\CPV\docs\task_index.md` if task state or readiness changed.
- Do not assume the user will manually save anything for you.
