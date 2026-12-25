# EVROSTAR HEN — Independent Implementation Plan

**Target consoles:** PS4 Fat, PS4 Slim, PS4 Pro  
**Target firmware range:** 13.00–14.05 inclusive  
**Status:** Research and engineering prototype; not activated.

## Product decision

EVROSTAR HEN is an independent project. It will not rebrand GoldHEN, ship GoldHEN as its own payload, or depend on a third-party host as its implementation.

The target is the full PS4 family and firmware range above. This is a development target, not a claim that every combination is currently compatible.

## Compatibility matrix

| Console family | Firmware target | Verified status |
|---|---|---|
| PS4 Fat | 13.00–14.05 | Not verified |
| PS4 Slim | 13.00–14.05 | Not verified |
| PS4 Pro | 13.00–14.05 | Not verified |

Every exact model/firmware combination needs its own recorded test result. A result on one console or firmware must not be generalized to another.

## Required components

1. **EVROSTAR UI** — project identity, status display, diagnostics and user-facing controls.
2. **Firmware/profile layer** — explicit model and firmware identification; unsupported profiles fail closed.
3. **Userland research layer** — documented, reproducible research for each exact firmware and browser environment.
4. **Privilege-boundary research layer** — separately reviewed and tested implementation. No claim of kernel access is made without a verifiable test.
5. **EVROSTAR loader interface** — documented interface for loading only authorized, integrity-checked project artifacts.
6. **Release verification** — source provenance, license review, SHA-256 hashes, build instructions and test records.

## Release gates

- Gate A: source tree, build process and license are documented.
- Gate B: firmware and console profile identification is verified on each target.
- Gate C: each component has reproducible tests and a documented recovery path.
- Gate D: end-to-end activation is demonstrated on each exact model/firmware combination claimed as supported.
- Gate E: release artifacts are signed or hash-pinned and independently reviewed.

A gate cannot be marked complete based on a webpage loading, a browser benchmark, a third-party claim, or a successful test on a different firmware or console family.

## Safety rules

- Do not repeatedly retry a stage that has previously frozen the console.
- Do not update system software as part of this project.
- Do not execute unreviewed binaries or payloads.
- Do not label third-party code or payloads as EVROSTAR.
- Keep launch disabled until the end-to-end test and release gates are complete.

## Current verified state

- EVROSTAR UI and browser diagnostics exist.
- A profile-validation Core exists.
- The release manifest rejects unknown and missing artifacts.
- No independently verified WebKit-to-privilege chain or EVROSTAR HEN payload is currently included.
- **Activation status: NOT ACTIVE.**

## Next engineering milestone

Implement and test the non-privileged profile, diagnostics, artifact-manifest and loader-contract layers for the complete target matrix. Any privileged research must undergo independent source, safety, licensing and recovery review before it can be considered for testing.
