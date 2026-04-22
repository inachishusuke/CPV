# Future Extension Points

## Purpose
This document records extension-aware boundaries without turning future features into present obligations.

## Rule Of Use
An extension point is a place where future change should be possible.
It is not authorization to implement the future feature now.

## Candidate Extension Areas

### Additional Input Formats
Future possibility:

- formats beyond LAS, such as E57

Current rule:

- design should avoid needless LAS hard-coding where a clean abstraction is natural
- no E57 implementation is part of MVP

### Additional Rendering Targets
Future possibility:

- HMD or XR-oriented rendering targets

Current rule:

- desktop rendering abstractions may avoid unnecessary coupling
- no HMD/OpenXR/Quest 3 source may be created in MVP

### Acceleration Paths
Future possibility:

- GPU/CUDA-backed processing or rendering support

Current rule:

- interfaces may remain open to alternate execution strategies
- no CUDA/GPU source may be created in MVP

### Additional Analysis Workflows
Future possibility:

- richer processing pipelines
- dataset comparison
- advanced colorization pipelines

Current rule:

- current contracts should not block future growth unnecessarily
- MVP does not include multi-point-cloud comparison or image-projection coloring

## Extension-Safe Design Guidance
To remain extension-safe without overbuilding:

- separate data ownership clearly
- separate scene content from view options
- separate app truth from transient viewer state
- separate display-target processing from export-target processing

## Anti-Pattern
Do not create:

- empty future-only source modules
- speculative interfaces with no current consumer and no contract need
- abstract factories or plugin systems justified only by excluded features

## Approval Threshold
If a proposed abstraction exists only for a non-goal feature and does not materially simplify MVP design, it should be rejected for MVP.

