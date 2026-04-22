# Known Limitations

## Purpose
This document records current MVP constraints discovered and confirmed through staged implementation and stabilization.
It is descriptive only; it does not expand scope or create new feature requirements.

## Confirmed MVP Limitations

- LAS support is limited to versions `1.2` and `1.3` with point formats `0` through `3`.
- Extra bytes beyond the standard size of LAS point formats `0-3` are ignored on load and are not preserved on save.
- LAS export writes only dimensions explicitly represented in `BasicPointCloud`; waveform data and LAS `1.4` fields are not emitted.
- Processing is limited to deterministic stride-based decimation and axis-aligned ROI filtering.
- Processing, load, and save orchestration are synchronous; no progress reporting, background execution, or cancellation is provided.
- Scene integration accepts display-target point-cloud outputs only; export-target outputs are not turned into `RenderScene`.
- Desktop rendering uses a simple orthographic projection model for MVP behavior and tests, not a GPU backend or CloudCompare-style viewport model.
- Desktop coloring is limited to RGB, intensity grayscale, and Z-based gradient coloring exposed by the scene layer.
- Desktop overlays are limited to the optional bounds rectangle controlled by `RenderViewOptions.toggles["show_bounds"]`.
- The UI shell exposes backend-neutral coordination snapshots and orchestration methods rather than a concrete widget toolkit implementation.
- Explicit processing/export references are stored in `AppState.workflow_settings` because the frozen `AppState` field set remains unchanged.
- Export orchestration exposes explicit source-target and export-target LAS save paths only; there is no separate display-target export flow.

## CloudCompare Compatibility Note

- CloudCompare is not treated as a behavior-specification target for this MVP.
- Differences from CloudCompare, including projection behavior, interaction detail, or advanced visualization features, should be interpreted as known MVP limitations unless a later approved contract explicitly requires parity.
