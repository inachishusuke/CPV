# Task Index

## Purpose
This document defines the ordered task pipeline, ownership emphasis, required inputs, and unblock conditions for `T1` through `T10`.

## Global Rule
Every task must read:

- [AGENTS.md](/D:/CPV/AGENTS.md)
- [doc/role_definition.md](/D:/CPV/doc/role_definition.md)
- its required handoff inputs

If required inputs are absent or unresolved, return `waiting` and do not implement.

## Current Status Snapshot
- `T1`: completed
- `T2`: completed
- `T3`: completed
- `T4`: completed
- `T5`: completed
- `T6`: completed
- `T7`: completed
- `T8`: completed
- `T9`: completed
- `T10`: completed

## T1: Contract Freeze
Primary role:

- A

Purpose:

- validate and freeze shared contract interpretation for downstream implementation

Required inputs:

- `AGENTS.md`
- `doc/role_definition.md`
- supervisory `docs/` set

Primary outputs:

- clarified contract decisions within allowed scope
- `handoff/T1_contract_freeze.md`

Unblocks:

- `T2`

## T2: Core Foundation
Primary role:

- B

Purpose:

- establish core implementation foundations consistent with frozen contracts

Required inputs:

- `handoff/T1_contract_freeze.md`

Primary outputs:

- core foundation artifacts within task scope
- `handoff/T2_core_foundation.md`

Unblocks:

- `T3`

## T3: IO LAS
Primary role:

- B

Purpose:

- implement LAS input/output boundary within MVP scope

Required inputs:

- `handoff/T1_contract_freeze.md`
- `handoff/T2_core_foundation.md`

Primary outputs:

- LAS IO artifacts within task scope
- `handoff/T3_io_las.md`

Unblocks:

- `T4`

## T4: Scene
Primary role:

- D

Purpose:

- establish scene-layer construction and renderable scene contracts in code

Required inputs:

- `handoff/T1_contract_freeze.md`
- `handoff/T2_core_foundation.md`
- `handoff/T3_io_las.md`

Primary outputs:

- scene-layer artifacts within task scope
- `handoff/T4_scene.md`

Unblocks:

- `T5`, `T7`

## T5: Desktop Render
Primary role:

- D

Purpose:

- implement desktop renderer behavior consuming scene-layer outputs

Required inputs:

- `handoff/T4_scene.md`

Primary outputs:

- desktop renderer artifacts within task scope
- `handoff/T5_desktop_render.md`

Unblocks:

- `T6`

## T6: UI Shell
Primary role:

- E

Purpose:

- build the desktop UI shell and app-level coordination surface

Required inputs:

- `handoff/T1_contract_freeze.md`
- `handoff/T2_core_foundation.md`
- `handoff/T3_io_las.md`
- `handoff/T4_scene.md`
- `handoff/T5_desktop_render.md`

Primary outputs:

- UI shell artifacts within task scope
- `handoff/T6_ui_shell.md`

Unblocks:

- `T7`

## T7: Processing
Primary role:

- C

Purpose:

- implement MVP processing behavior including output-target distinction

Required inputs:

- `handoff/T1_contract_freeze.md`
- `handoff/T2_core_foundation.md`
- `handoff/T4_scene.md`
- `handoff/T6_ui_shell.md`

Primary outputs:

- processing artifacts within task scope
- `handoff/T7_processing.md`

Unblocks:

- `T8`, `T9`, `T10`

## T8: Scene Integration
Primary role:

- integration task across C and D boundaries

Purpose:

- connect processing outputs to scene construction without violating ownership rules

Required inputs:

- `handoff/T3_io_las.md`
- `handoff/T4_scene.md`
- `handoff/T7_processing.md`

Primary outputs:

- scene integration artifacts within task scope
- `handoff/T8_scene_integration.md`

Unblocks:

- `T9`, `T10`

## T9: UI Desktop Integration
Primary role:

- integration task across D and E boundaries

Purpose:

- connect desktop UI shell, scene integration, and desktop renderer into a usable MVP path

Required inputs:

- `handoff/T3_io_las.md`
- `handoff/T5_desktop_render.md`
- `handoff/T6_ui_shell.md`
- `handoff/T7_processing.md`
- `handoff/T8_scene_integration.md`

Primary outputs:

- UI/desktop integration artifacts within task scope
- `handoff/T9_ui_desktop_integration.md`

Unblocks:

- `T10`

## T10: Stabilization
Primary role:

- E with repository-wide stabilization responsibility

Purpose:

- stabilize the integrated MVP without expanding scope

Required inputs:

- `handoff/T3_io_las.md`
- `handoff/T5_desktop_render.md`
- `handoff/T6_ui_shell.md`
- `handoff/T7_processing.md`
- `handoff/T8_scene_integration.md`
- `handoff/T9_ui_desktop_integration.md`

Primary outputs:

- stabilization artifacts within task scope
- `handoff/T10_stabilization.md`

## Dependency Interpretation Rule
If a task's nominal upstream handoff exists but does not clearly state completion, limitations, and unblock conditions, the downstream task should treat that input as unresolved and return `waiting`.
