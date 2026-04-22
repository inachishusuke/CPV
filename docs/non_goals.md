# Non-Goals

## Purpose
This document records explicit non-goals for the MVP so that downstream tasks do not expand scope by convenience or anticipation.

## Feature Non-Goals
The following features are out of scope:

- E57 support
- CUDA implementation
- HMD implementation
- OpenXR implementation
- Quest 3 implementation
- multi-point-cloud comparison
- image-projection coloring

## Implementation Non-Goals
The following implementation directions are also out of scope:

- creating placeholder source trees for future XR/HMD systems
- creating placeholder CUDA/GPU kernels or acceleration modules
- introducing compatibility shims for unsupported formats without a current MVP need
- designing UI or state around multi-dataset comparison workflows

## Architectural Non-Goals
The project should not:

- collapse source data, scene data, and view state into one object model
- use the renderer as an alternate processing engine
- embed processing rules inside the UI layer
- use future extensibility as a reason to weaken current module boundaries

## Process Non-Goals
Downstream tasks should not:

- fill future handoffs with speculative completion claims
- implement blocked tasks while prerequisites remain unresolved
- silently change shared contracts outside approved documents

## Non-Goal Interpretation Rule
If work appears adjacent to an MVP concern but directly serves a non-goal feature, it should remain excluded.

Examples:

- generic XR hooks intended only for future HMD support remain excluded
- GPU-only optimization paths remain excluded
- comparison-oriented scene grouping remains excluded

