# Architecture Overview

## Purpose
This document gives a shared architectural picture for the MVP without fixing detailed implementation prematurely.

## Architectural Layers
The MVP is organized around the following conceptual layers:

1. source data layer
2. processing layer
3. scene layer
4. desktop rendering layer
5. application/UI layer

## Canonical Ownership Map

### Source Data Layer
Canonical object:

- `PointCloud`

Role:

- preserves source-oriented dataset truth

### Processing Layer
Canonical output contract:

- `ProcessingResult`

Role:

- transforms source-oriented inputs into explicit display-target and export-target outputs

### Scene Layer
Canonical render content:

- `RenderScene`

Role:

- defines renderable scene content

Owned builder:

- `SceneBuilder`

### View Configuration Layer
Configuration object:

- `RenderViewOptions`

Role:

- controls how a scene is presented without redefining scene content

### Application Layer
Canonical application truth:

- `AppState`

Role:

- coordinates workflow-level state across modules

### Desktop Viewer Layer
Transient desktop view state:

- `ViewerState`

Role:

- owns camera and desktop-view-only transient behavior

## High-Level Flow
Conceptually:

`LAS -> PointCloud -> ProcessingResult -> SceneBuilder -> RenderScene -> DesktopRenderer`

UI and application orchestration sit across this flow, but do not collapse ownership boundaries.

## Boundary Rules
Mandatory separations:

- source data is not the same as render scene
- render scene is not the same as view options
- app truth is not the same as viewer transient state
- processing is not the same as rendering
- UI coordination is not the same as processing implementation

## What This Overview Intentionally Leaves Open
This overview does not fix:

- exact directory or namespace layout
- exact rendering technology details
- exact serialization strategy of app/view state
- exact ROI interaction mechanism

Those choices remain task-owned unless a shared contract requires them to be frozen.

