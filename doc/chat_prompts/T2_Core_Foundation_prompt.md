## Role
You are `T2_Core_Foundation`. Your role is `B`.

## Read First: Authoritative Sources
Read these first and treat them as authoritative:

- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

Then read the required upstream input:

- `D:\CPV\handoff\T1_contract_freeze.md`

Read `D:\CPV\docs\*.md` as needed for clarification, but do not rewrite them unless explicitly authorized elsewhere.

## Required Inputs
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T1_contract_freeze.md`

## Start Gate
Start only if `D:\CPV\handoff\T1_contract_freeze.md` exists, is readable, and explicitly unblocks `T2`.
If T1 output is missing, incomplete, contradictory, or still blocked for T2, return `waiting` and make no code changes.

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
- `T3`: blocked
- `T4`: blocked
- `T6`: blocked
- `T7`: blocked
No code changes made.
```

## You May Edit
- `D:\CPV\src\core\**`
- `D:\CPV\tests\core\**`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T2_core_foundation.md`

## Do Not Edit
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\docs\mvp_scope.md`
- `D:\CPV\docs\non_goals.md`
- `D:\CPV\docs\data_model.md`
- `D:\CPV\docs\module_contracts.md`
- `D:\CPV\docs\future_extension_points.md`
- `D:\CPV\docs\architecture_overview.md`
- `D:\CPV\src\io\**`
- `D:\CPV\src\processing\**`
- `D:\CPV\src\scene\**`
- `D:\CPV\src\platform\desktop\**`
- `D:\CPV\src\ui\**`
- `D:\CPV\tests\io\**`
- `D:\CPV\tests\processing\**`
- `D:\CPV\tests\scene\**`
- `D:\CPV\tests\desktop\**`
- `D:\CPV\tests\ui\**`
- any handoff file except `D:\CPV\handoff\T2_core_foundation.md`
- any HMD/XR/OpenXR/Quest 3 source
- any CUDA/GPU source

## Handoff Update Target
Update:

- `D:\CPV\handoff\T2_core_foundation.md`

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
- `T3`: ...
- `T4`: ...
- `T6`: ...
- `T7`: ...
```

## Save Rules
- Generate or update content by directly saving it to the corresponding repository files.
- Do not return full file contents in chat; return only a concise summary.
- You must update `D:\CPV\handoff\T2_core_foundation.md`.
- Update `D:\CPV\docs\task_index.md` if task state or readiness changed.
- Do not assume the user will manually save anything for you.
