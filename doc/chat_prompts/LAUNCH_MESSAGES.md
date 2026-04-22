# Launch Messages

Use `D:\CPV\doc\chat_prompts` as the authoritative prompt directory.
Use only the repository task paths defined by the current prompt set:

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

## T1_Contract_Freeze
- Launch:
  - `Read D:\CPV\doc\chat_prompts\T1_Contract_Freeze_prompt.md, load the required inputs and handoff, verify the start gate, and proceed only if unblocked.`
- If `waiting` is returned:
  - `Resolve the reported supervisory document contradiction or missing input first, then relaunch with the same message.`

## T1_Review
- Launch:
  - `Read D:\CPV\doc\chat_prompts\T1_Review_prompt.md, load the required inputs and handoffs, review only, save findings to D:\CPV\handoff\T1_review.md, and proceed only if unblocked.`
- If `waiting` is returned:
  - `Provide the missing review input or finish T1 contract freeze first, then relaunch with the same message.`

## T2_Core_Foundation
- Launch:
  - `Read D:\CPV\doc\chat_prompts\T2_Core_Foundation_prompt.md, load D:\CPV\handoff\T1_contract_freeze.md, verify the start gate, and proceed only if unblocked.`
- If `waiting` is returned:
  - `Update T1 handoff so it explicitly unblocks T2, then relaunch with the same message.`

## T3_LAS_IO
- Launch:
  - `Read D:\CPV\doc\chat_prompts\T3_LAS_IO_prompt.md, load D:\CPV\handoff\T1_contract_freeze.md and D:\CPV\handoff\T2_core_foundation.md, verify the start gate, and proceed only if unblocked.`
- If `waiting` is returned:
  - `Complete or correct the blocking T1/T2 handoff condition first, then relaunch with the same message.`
