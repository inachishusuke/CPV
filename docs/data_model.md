# Data Model

## Purpose
This document defines the conceptual data model and ownership boundaries for the MVP.
It is intentionally contract-level and does not prescribe exact implementation classes, namespaces, or file layout.

## Core Entities

### PointCloud
Meaning:
Canonical source data for a point-cloud dataset loaded into the application.

Required role:

- represents source-oriented point attributes and metadata relevant to MVP workflows
- remains the canonical basis from which later processing and scene generation derive

Must not:

- become renderer-specific scene content
- absorb desktop-view transient state
- serve as a surrogate for processed/export result containers

### ProcessingResult
Meaning:
A processing output contract that preserves separation between display-target output and export-target output.

Required role:

- expose, directly or indirectly, a clear distinction between data prepared for on-screen display and data prepared for re-save/export
- allow downstream consumers to know which output is intended for which purpose
- preserve diagnostics and/or metadata separately from display-target and export-target payloads

Minimum structural expectation:
The distinction among the following must be unambiguous through structure, naming, or an explicit contract:

- display-target output
- export-target output
- diagnostics and/or metadata

This means a consumer must be able to determine, without inference, which part is intended for display, which part is intended for export, and which part carries status, diagnostics, or metadata.

Must not:

- merge display and export outputs into one ambiguous payload without target semantics
- hide diagnostics or metadata inside an unlabeled mixed payload
- become application-global mutable state by default

### RenderScene
Meaning:
Canonical renderable scene content derived from source and/or processed data for desktop rendering.

Required role:

- represent what the renderer needs as scene content
- remain stable as the render-facing content boundary

Must not:

- store desktop transient controls that belong to `ViewerState`
- be used as the general application source of truth

### RenderViewOptions
Meaning:
View configuration that affects how a scene is presented rather than what the scene canonically contains.

Examples of category:

- coloring mode selection
- point size preferences
- view toggles that do not redefine scene content

Required rule:

- must remain separate from `RenderScene`

### AppState
Meaning:
Application-level source of truth across the desktop MVP.

Typical responsibility category:

- currently loaded dataset references
- selected workflow-level settings
- durable UI/application state relevant beyond a single render frame

Minimum responsibility expectation:
`AppState` must be capable of representing at least the following:

- active canonical source dataset reference
- application-level status and/or error state
- active render-scene reference or equivalent scene linkage
- workflow-level settings

Required rule:

- these responsibilities must remain expressible at the application-state level
- they must not be offloaded to `ViewerState` or UI-local state merely for convenience

Must not:

- absorb desktop-only transient camera or manipulation details that belong to `ViewerState`
- rely on UI-local state as the effective source of truth for application-level workflow state

### ViewerState
Meaning:
Desktop-view-only transient state.

Typical responsibility category:

- camera/navigation transient state
- short-lived interaction state tied to viewing
- non-durable presentation state

Must not:

- become the main source of application truth
- own processing outputs as durable data

## Data Flow Model
Expected conceptual flow:

1. LAS input populates `PointCloud`.
2. Processing consumes canonical source-oriented inputs and produces `ProcessingResult`.
3. Scene-building derives `RenderScene` from approved upstream inputs only.
4. Desktop rendering consumes `RenderScene` together with `RenderViewOptions` and relevant `ViewerState`.
5. UI coordinates through `AppState` and task-owned boundaries without embedding processing logic.

Approved upstream inputs for scene-building are limited to:

- canonical source-oriented data
- explicitly defined display-target processing outputs

Scene-building must not:

- perform direct LAS parsing or ad hoc LAS re-interpretation
- re-implement processing internals or reconstruct processing decisions implicitly
- depend on UI-local state as an input source for canonical scene content

## Identity And Mutation Guidance
This document does not lock exact immutability strategy.
However, all implementations should preserve conceptual clarity about:

- what is canonical source data
- what is processed output
- what is render content
- what is app-level truth
- what is desktop-transient view state

If an implementation choice blurs these categories, it violates the contract even if it compiles.

## Minimum Contract Expectations
Any code-level data model must make the following possible:

- identify the active canonical source dataset
- distinguish display decimation from export decimation outputs
- construct a render scene without redefining source truth
- apply view options without mutating canonical scene meaning
- keep application truth distinct from transient viewer behavior

## T1 Frozen MVP Contract Names
To remove blocking ambiguity for downstream tasks, the following shared names are frozen for the MVP baseline contract skeletons:

- `ProcessingResult` exposes `display_output`, `export_output`, and `diagnostics`
- `AppState` exposes `active_point_cloud`, `active_render_scene`, `workflow_settings`, `status`, and `error`
- `RenderViewOptions` remains a separate object from `RenderScene`; it must not be stored as canonical scene content
- `AppState` does not absorb `ViewerState`; desktop-transient view behavior remains outside app-level truth

These names freeze shared boundary intent only.
They do not force payload class internals, storage strategy, rendering backend choice, or ROI interaction mechanics.
