# EVROSTAR HEN — Phase 0: project start and engineering gates

**Target:** PS4 Slim, system software 14.05  
**Project:** EVROSTAR HEN  
**Started:** 2026-12-25  
**State:** engineering scaffold / research only

This file is the execution record for starting the project from a clean engineering baseline. It is not a jailbreak, exploit, payload, or proof of HEN activation.

## Objective

Build a real, reproducible chain with separately testable boundaries:

1. WebKit userland entry for the exact PS4 14.05 browser/runtime.
2. A public, permission-cleared kernel stage compatible with that userland result.
3. A documented HEN loader/payload compatible with the resulting privilege and firmware.
4. A console-side verifier that reports success only from actual evidence on the PS4.

The console model and firmware are separate compatibility inputs. Selecting a model/firmware in the website is not execution.

## Phase 0 — baseline

- [x] Confirm target: PS4 Slim / 14.05 (user-reported).
- [x] Keep the release manifest fail-closed: `research-only`, `launch_allowed: false`, no approved artifacts.
- [x] Keep browser diagnostics read-only and local.
- [x] Record previous console-side failures; do not ask for blind repeated attempts.
- [x] Establish a fixed-revision candidate review record.
- [ ] Capture the exact CUH model from the console label/System Information if it becomes relevant to a candidate's hardware-specific limitation.
- [ ] Run the repository's current metadata/test workflow after this phase record is committed.

## Phase 1 — WebKit source qualification

Candidate lead: `X-F1REBALL-X/ps4-jb`, inspected revision  
`e915ba6cf3de1d0d8a9713b8817471a61e7a8512`.

The upstream README claims support through 14.05 and a GoldHEN v2.4b19.3 path. This is an upstream claim, not an EVROSTAR hardware result.

Before any integration, record and verify:

- exact source revision and file inventory;
- every font, worker, script, and binary dependency;
- SHA-256 for every artifact;
- license and attribution for each component, not just the top-level repository;
- telemetry/network destinations and whether any data leaves the console;
- auto-start/retry behavior and safe recovery after allocation/worker failure;
- independent review and reproducible 14.05 evidence.

**Current decision:** candidate is not approved for EVROSTAR deployment. No exploit source or binary is copied into this repository by this phase.

## Phase 2 — kernel-stage qualification

A kernel component is eligible only when its source is public, its license/permission allows the intended use, the exact 14.05 target is documented, dependencies are complete, and its interaction with the selected userland stage is independently reviewed.

Private responsible-disclosure material is excluded. A research note, information leak, or root-only proof is not automatically a usable kernel chain or HEN loader.

**Current decision:** no approved kernel artifact.

## Phase 3 — HEN loader qualification

Require a documented loader/payload handoff, immutable source/release identity, verified hash, explicit firmware support, provenance/license, and a clear failure result. Do not infer 14.05 support from a payload name or a third-party page's selector.

**Current decision:** no approved HEN loader artifact.

## Phase 4 — hardware validation

A release candidate must be tested on the target PS4 Slim / 14.05 with:

- stage-specific evidence (userland, kernel, loader);
- no hidden telemetry or unreviewed external requests;
- safe failure/recovery behavior;
- at least two independent successful runs;
- reboot behavior documented separately from temporary activation;
- console-side proof of the HEN state.

A website message, browser API check, GitHub Actions pass, or selected dropdown is not proof of HEN activation.

## Release rule

Do not change `manifest.json` to allow launch until all phases have passed. Unknown, missing, mismatched, or unlicensed artifacts must be rejected. Never report HEN as active without console-side evidence.

## Immediate next engineering task

Complete the dependency/provenance audit of the fixed WebKit candidate revision, then decide whether it can be used lawfully and safely as a research reference. If it fails any gate, reject it and continue searching for an eligible source rather than silently substituting files.
