# Module Contracts

## Purpose
This document defines contract boundaries among major MVP modules.
It is not a file map and does not force a specific package structure.

## Core Module
Responsibilities:

- host shared foundational abstractions consistent with `docs/data_model.md`
- provide reusable types/utilities required across io, processing, scene, renderer, and app layers

Must not:

- encode UI behavior
- encode renderer-only scene semantics unless explicitly shared by contract

## IO Module
Responsibilities:

- load LAS into canonical source-oriented structures
- support re-save/export paths needed by MVP

Must not:

- become the owner of processing policy
- embed renderer-facing scene formation

## Processing Module
Responsibilities:

- execute MVP-approved transformations such as decimation and ROI-related processing
- produce outputs with explicit target distinction for display vs export

Must not:

- collapse target distinctions
- absorb scene-building responsibility
- live in the UI layer

## Scene Module
Responsibilities:

- own scene construction logic
- host `SceneBuilder`
- define or assemble `RenderScene` as canonical renderable content

Must not:

- absorb view-only transient concerns
- duplicate processing internals

## Desktop Renderer Module
Responsibilities:

- render desktop-visible content from `RenderScene`
- consume view-related options without redefining scene ownership

Must not:

- re-implement processing
- become the source of truth for application data
- introduce HMD/XR source during MVP

## UI Module
Responsibilities:

- expose desktop user workflows for MVP scope
- coordinate application actions through approved state and service boundaries

Must not:

- own processing logic
- directly redefine shared contracts
- treat desktop viewer state as the application source of truth

## Application State Layer
Responsibilities:

- maintain `AppState` as application-level source of truth
- coordinate loaded data references, workflow status, and cross-module orchestration

Must not:

- replace scene-layer ownership of `RenderScene`
- replace viewer-layer ownership of transient desktop state

## Viewer State Layer
Responsibilities:

- maintain `ViewerState` for desktop-view-only transient state

Must not:

- become durable app state
- silently store processing/business truth

## Integration Rules
Required cross-module rules:

- processing may feed scene construction, but scene construction is still scene-owned
- renderer may consume scene outputs, but renderer does not own processing semantics
- UI may trigger processing, but UI does not implement processing
- app state may reference scene/view/process outputs, but ownership boundaries remain intact

## Allowed Contract Evolution
Contracts may be refined later only if the refinement:

- preserves the canonical design rules
- does not retroactively broaden MVP scope
- is explicitly reflected in supervisory documentation or approved handoff updates

