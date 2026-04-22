# cloudpointviewer Project Control

## Purpose
This repository is managed under a staged, contract-first workflow.

This file is the primary execution rulebook for all downstream task chats `T1` through `T10`.

## Project Scope
MVP includes only the following:

- LAS input
- Point cloud display
- RGB / intensity / Z-based coloring
- Display decimation
- Export decimation
- ROI
- Re-save/export
- Standard desktop display operation

MVP excludes the following:

- E57 support
- CUDA implementation
- HMD implementation
- OpenXR implementation
- Quest 3 implementation
- Multi-point-cloud comparison
- Image-projection coloring

## Canonical Design Rules
The following rules are mandatory and override local implementation preference.

1. `PointCloud` is canonical source data.
2. `RenderScene` is canonical renderable scene content.
3. `RenderViewOptions` must remain separate from `RenderScene`.
4. `AppState` is the application-level source of truth.
5. `ViewerState` is desktop-view-only transient state.
6. `ProcessingResult` must not ambiguously mix display-target output and export-target output.
7. `SceneBuilder` belongs to the scene layer.
8. UI must not own processing logic.
9. `DesktopRenderer` must not re-implement processing.
10. HMD/CUDA source implementations must not be created in MVP.

## Role Ownership
See `doc/role_definition.md` for the human-oriented role definition.

High-level split:

- A: contract and specification freeze
- B: core / io
- C: processing
- D: scene / desktop renderer
- E: UI / integration / stabilization

## Task Order
Tasks execute in this order:

`T1 -> T2 -> T3 -> T4 -> T5 -> T6 -> T7 -> T8 -> T9 -> T10`

No task may silently bypass unmet upstream dependencies.

## Required Inputs For Every Task Chat
Each task chat should read, at minimum:

- `AGENTS.md`
- `doc/role_definition.md`
- the task's required upstream handoff file(s)

If relevant contract documents are updated by approved supervisory action, downstream tasks must follow the latest approved version.

## Handoff Rule
Cross-task handoff must happen through files in `handoff/`, not by relying on prior chat history.
Task chats should prefer repository files over conversational recap whenever possible.

## Task Tracking
`docs/task_index.md` is the lightweight status index for T1 through T10.
Each task that completes work should update its own status entry.

## Initial Control Generation Limits
At project start, supervisory setup may generate only:

- `AGENTS.md`
- `doc/role_definition.md`
- initial docs in `docs/`
- handoff templates in `handoff/`
- waiting-style task prompts for T1 through T10

It must not generate:

- implementation source files under `src/`
- concrete test implementations under `tests/`
- XR/HMD/OpenXR/Quest source files
- CUDA/GPU source files
- pre-filled downstream task results

## Waiting Protocol
If prerequisites are not satisfied, the task must not begin implementation.

Required behavior:

1. Return `waiting` status.
2. State exactly which prerequisite document or handoff is missing, unresolved, or contradictory.
3. State what condition would unblock execution.
4. Do not create implementation source as a workaround.

Suggested format:

```md
Status: waiting
Task: Tn_<name>
Blocked by:
- missing ...
- unresolved ...
Unblock condition:
- ...
No code changes made.
```

## Allowed Outputs In Downstream Task Chats
Downstream tasks may create or update only the files appropriate to their assigned scope.
They should avoid speculative artifacts outside their task boundary.

In particular:

- no HMD/XR/OpenXR/Quest 3 source
- no CUDA/GPU source
- no speculative future-module implementation
- no silent contract rewrites

## Contract Discipline
If a task discovers ambiguity:

1. First check `docs/` and the relevant handoff file.
2. If the ambiguity is still unresolved, return `waiting`.
3. Do not locally redefine shared contracts unless the supervisory flow explicitly authorizes that change.

## Non-Goals Of This Supervisory Chat
This supervisory chat does not produce:

- implementation source under `src/`
- concrete tests under `tests/`
- advanced platform source for XR/HMD/GPU
- fully realized downstream deliverables ahead of task execution

## Source Of Truth Documents
Primary repository control documents:

- `AGENTS.md`
- `doc/role_definition.md`
- `docs/mvp_scope.md`
- `docs/non_goals.md`
- `docs/data_model.md`
- `docs/module_contracts.md`
- `docs/future_extension_points.md`
- `docs/task_index.md`
- `docs/architecture_overview.md`

## Operating Principle
Freeze what must be shared.
Defer what should remain implementation-owned.
