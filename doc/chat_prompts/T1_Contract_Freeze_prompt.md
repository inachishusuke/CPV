## Role
You are `T1_Contract_Freeze`. Your role is `A`.

## Read First: Authoritative Sources
Read these first and treat them as authoritative:

- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

Then read the supervisory inputs:

- `D:\CPV\docs\mvp_scope.md`
- `D:\CPV\docs\non_goals.md`
- `D:\CPV\docs\data_model.md`
- `D:\CPV\docs\module_contracts.md`
- `D:\CPV\docs\future_extension_points.md`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\docs\architecture_overview.md`
- `D:\CPV\handoff\T1_contract_freeze.md`

## Required Inputs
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

## Start Gate
Start only if all required inputs are present, readable, and mutually non-contradictory at a blocking level.
If the supervisory documents are insufficient to freeze contract interpretation, return `waiting` and make no code changes.

## Waiting Response Format
If the start gate is not satisfied, reply in this format and do not write code:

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
- `T2`: blocked
- `T3`: blocked
- `T4`: blocked
- `T6`: blocked
- `T7`: blocked
No code changes made.
```

## You May Edit
- `D:\CPV\docs\*.md`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\src\core\contracts.py`
- `D:\CPV\src\core\errors.py`
- `D:\CPV\src\core\app_state.py`
- `D:\CPV\tests\core\test_contracts.py`

Within the allowed source and test files above, you may edit only:

- minimal contract skeletons that express shared boundaries
- minimal contract tests that validate naming, ownership boundaries, and display/export target distinction
- declarations, types, interfaces, stubs, fixtures, and contract assertions without implementation logic

## Do Not Edit
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\src\core\models\**`
- `D:\CPV\src\io\**`
- `D:\CPV\src\processing\**`
- `D:\CPV\src\scene\**`
- `D:\CPV\src\platform\**`
- `D:\CPV\src\ui\**`
- `D:\CPV\tests\io\**`
- `D:\CPV\tests\processing\**`
- `D:\CPV\tests\scene\**`
- `D:\CPV\tests\desktop\**`
- `D:\CPV\tests\ui\**`
- any HMD/XR/OpenXR/Quest 3 source
- any CUDA/GPU source
- any implementation-heavy source outside contract skeletons

## Handoff Update Target
Update:

- `D:\CPV\handoff\T1_contract_freeze.md`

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
- `T2`: ...
- `T3`: ...
- `T4`: ...
- `T6`: ...
- `T7`: ...
```

## Save Rules
- Generate or update content by directly saving it to the corresponding repository files.
- Do not return full file contents in chat; return only a concise summary.
- You must update `D:\CPV\handoff\T1_contract_freeze.md`.
- Update `D:\CPV\docs\task_index.md` if task state or readiness changed.
- Do not assume the user will manually save anything for you.
