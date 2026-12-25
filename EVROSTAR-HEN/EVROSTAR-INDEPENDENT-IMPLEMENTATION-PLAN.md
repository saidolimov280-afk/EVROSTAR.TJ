# EVROSTAR HEN — Independent Implementation Plan

**Target:** PS4 Slim, system software 14.05  
**Project:** EVROSTAR HEN  
**Status:** Research and engineering prototype; not activated.

## Product decision

EVROSTAR HEN is an independent project. It will not rebrand GoldHEN, ship GoldHEN as its own payload, or depend on a third-party host as its implementation.

## Required components

1. **EVROSTAR UI** — project identity, status display, diagnostics and user-facing controls.
2. **Firmware/profile layer** — explicit model and firmware identification; unsupported profiles fail closed.
3. **Userland research layer** — documented, reproducible research for the exact firmware and browser environment.
4. **Privilege-boundary research layer** — a separately reviewed and tested implementation. No claim of kernel access is made without a verifiable test.
5. **EVROSTAR loader interface** — a documented interface for loading only authorized, integrity-checked project artifacts.
6. **Release verification** — source provenance, license review, SHA-256 hashes, build instructions and test records.

## Release gates

- Gate A: source tree, build process and license are documented.
- Gate B: firmware identification is verified on the target console.
- Gate C: each component has reproducible tests and a documented recovery path.
- Gate D: end-to-end activation is demonstrated on the exact PS4 Slim 14.05 target.
- Gate E: release artifacts are signed or hash-pinned and independently reviewed.

A gate cannot be marked complete based on a webpage loading, a browser benchmark, a third-party claim, or a successful test on a different firmware.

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

Implement and test the non-privileged EVROSTAR profile, diagnostics, artifact-manifest and loader-contract layers. Research requiring privilege escalation remains blocked until its source, safety, licensing and recovery requirements can be reviewed.
