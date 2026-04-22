# Role Definition

## Purpose
This document fixes responsibility boundaries for the `cloudpointviewer` MVP workflow.
It defines what each role owns, what each role must not decide alone, and how work flows from `T1` to `T10`.

## Shared Principles
All roles must follow these principles:

- preserve the canonical design rules from `AGENTS.md`
- prefer explicit contracts over inferred behavior
- avoid speculative expansion outside MVP
- avoid implementing downstream concerns early
- future XR/HMD and CUDA support may be prepared only through boundary preservation, not through MVP source implementation
- stop and return `waiting` when upstream prerequisites are absent or unstable

## Role A: Contract And Specification Freeze
Primary focus:

- repository-level contract stabilization
- terminology consistency
- shared type boundary definition at the document level
- task dependency clarification

Role A owns:

- contract documents under `docs/`
- acceptance framing for shared abstractions
- clarification of ambiguous ownership between modules

Role A does not own:

- production implementation under `src/`
- renderer internals
- UI interaction behavior details beyond contract boundaries
- concrete processing algorithms

## Role B: Core / IO
Primary focus:

- foundational data structures approved by contract
- LAS input/output boundary implementation
- basic application plumbing needed by later modules

Role B owns:

- source-facing core types consistent with shared documents
- LAS ingest/export paths
- non-UI support modules required by scene, processing, and app layers
- `AppState`

Role B must not:

- embed UI policy into core types
- define processing semantics that belong to Role C
- define renderer scene semantics that belong to Role D

## Role C: Processing
Primary focus:

- point-cloud transformations for MVP workflows
- decimation behavior
- ROI-related data processing
- split of display-target vs export-target outputs

Role C owns:

- processing pipeline contracts in code
- processing result formation
- deterministic behavior of decimation/export-facing transformations

Role C must not:

- move scene ownership into processing
- create renderer-specific transient state
- hide export/display distinctions inside one ambiguous output

## Role D: Scene / Desktop Renderer
Primary focus:

- scene-layer construction
- renderer-facing scene content
- desktop renderer behavior for non-HMD display

Role D owns:

- `SceneBuilder`
- `RenderScene`
- `ViewerState`
- desktop renderer integration with scene content

Role D must not:

- duplicate processing logic
- move view-only options into canonical scene content
- introduce HMD/XR-specific source

## Role E: UI / Integration / Stabilization
Primary focus:

- app shell
- state wiring at application level
- desktop interaction integration
- final stabilization and MVP hardening

Role E owns:

- application shell and view composition
- `AppState` integration
- UI-to-processing invocation boundaries
- end-to-end stabilization across approved MVP modules

Role E must not:

- place processing logic directly in UI components
- redefine core contracts locally
- introduce unsupported platform expansions

## Cross-Role Ownership Boundaries
The following boundaries are strict:

- `PointCloud` belongs to shared source-data semantics, not renderer semantics.
- `RenderScene` belongs to scene/render representation, not application state truth.
- `RenderViewOptions` belongs to view configuration, not scene content.
- `AppState` owns app-level truth, not desktop-only camera/transient details.
- `ViewerState` owns transient desktop viewing state, not durable business data.
- `ProcessingResult` must preserve target distinction between display and export paths.

## Escalation Rule
If a role needs to cross its ownership boundary, it should not silently proceed.
It must either:

- rely on an already approved contract, or
- mark the task `waiting` and state the blocking ambiguity

## Task Mapping
Expected role emphasis by task:

- `T1`: A
- `T2`: B
- `T3`: B
- `T4`: D
- `T5`: D
- `T6`: E
- `T7`: C
- `T8`: C + D integration under task scope
- `T9`: D + E integration under task scope
- `T10`: E with repository-wide stabilization responsibility

This mapping does not override task-specific prerequisites in `docs/task_index.md`.

## Definition Of Done By Role
A role is done only when:

- its owned boundary is implemented or documented without leaking responsibility
- downstream consumers can proceed without reinterpreting the boundary
- handoff is updated with explicit unblock information

## Explicit Anti-Patterns
The following are considered contract violations:

- UI directly performs processing logic
- renderer silently reprocesses point data
- scene data stores viewer-only transient flags as canonical content
- processing results combine display/export outputs without distinction
- source code for HMD/CUDA appears in MVP scope
