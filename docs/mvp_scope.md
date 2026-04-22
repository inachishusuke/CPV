# MVP Scope

## Purpose
This document defines what the `cloudpointviewer` MVP must support.
Anything not listed here is out of scope unless explicitly added by supervisory revision.

## In-Scope User Outcomes
The MVP should enable a desktop user to:

- open a LAS file
- load point data into the application
- visualize the point cloud on a normal desktop display
- switch among RGB, intensity, and Z-based coloring modes where source data permits
- apply display-focused decimation for responsive viewing
- apply export-focused decimation for re-save workflows
- define and use ROI in the MVP-approved manner
- re-save/export processed point-cloud output

## In-Scope Functional Areas
Functional areas included in MVP:

- LAS input
- point-cloud canonical data handling
- renderable scene construction
- desktop rendering
- application state and viewer state separation
- processing pipeline for decimation and ROI-related output
- desktop UI shell sufficient for MVP workflows

## In-Scope Quality Targets
MVP should aim for:

- correct ownership boundaries across modules
- reproducible processing behavior
- no ambiguity between display and export outputs
- no reliance on unsupported platforms

## Scope Guardrails
MVP scope should be interpreted narrowly.
The presence of an extension point does not mean the extended feature belongs to MVP.

Examples:

- designing for optional future E57 does not include implementing E57 now
- preserving renderer abstraction does not include HMD support now
- leaving room for acceleration does not include CUDA now

## Deferred Detail Areas
The following may remain intentionally unspecified at this stage if not required for inter-module contracts:

- exact UI layout
- precise class/file structure under `src/`
- exact rendering backend choice details, unless needed by task-owned implementation
- exact ROI interaction UX details beyond contract-level expectations

## Exit Criterion For Scope Questions
If a requested behavior is not clearly represented in this document and not required to support an in-scope user outcome, it should be treated as out of MVP scope until formally approved.

