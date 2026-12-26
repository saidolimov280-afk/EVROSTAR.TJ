# EVROSTAR HEN — Independent Implementation Plan

**Target consoles:** PS4 Fat, PS4 Slim, PS4 Pro  
**Target firmware range:** 13.00–14.05 inclusive  
**Primary validation target:** PS4 Slim 14.05  
**Status:** Research and engineering prototype; not activated.

## Product decision

EVROSTAR HEN is an independent project. It will not rebrand GoldHEN, ship GoldHEN as its own payload, or depend on a third-party host as its implementation.

The target range is a development objective, not a claim that every model/firmware combination is compatible.

## Engineering work completed in Core 0.2.0

- Recognizes PS4 Fat, PS4 Slim and PS4 Pro target families.
- Validates firmware strings in the declared 13.00–14.05 range.
- Marks PS4 Slim 14.05 as the first research profile.
- Explicitly reports that profile recognition is not compatibility evidence.
- Keeps launch disabled and HEN inactive even if metadata stage flags are marked approved.
- Includes automated tests for supported and rejected profiles and fail-closed release behavior.

## Compatibility matrix

| Console family | Firmware target | Verified status |
|---|---|---|
| PS4 Fat | 13.00–14.05 | Not verified |
| PS4 Slim | 13.00–14.05 | Not verified |
| PS4 Pro | 13.00–14.05 | Not verified |

Every exact model/firmware combination needs its own recorded test result.

## Required components

1. **EVROSTAR UI** — project identity, status and diagnostics.
2. **Profile Core** — explicit model and firmware validation.
3. **Artifact manifest** — source provenance, license and SHA-256 for authorized artifacts.
4. **Loader contract** — a documented interface for approved project artifacts.
5. **Independent review and release verification** — reproducible tests and console-side evidence.

## Release gates

- Gate A: source tree, build process and license are documented.
- Gate B: model and firmware profile identification is verified.
- Gate C: every included component has reproducible tests and a documented recovery path.
- Gate D: end-to-end activation is demonstrated on each exact model/firmware combination claimed as supported.
- Gate E: release artifacts are hash-pinned and independently reviewed.

A gate cannot be marked complete based on a webpage loading, browser benchmark, third-party claim, or a successful test on a different firmware or console family.

## Safety and provenance

- Do not repeatedly retry a stage that has previously frozen the console.
- Do not update system software as part of this project.
- Do not execute unreviewed binaries or payloads.
- Do not label third-party code or payloads as EVROSTAR.
- Private responsible-disclosure material is excluded unless its owner explicitly authorizes use and redistribution.
- Keep launch disabled until the end-to-end test and release gates are complete.

## Current verified state

- EVROSTAR UI and browser diagnostics exist.
- Core 0.2.0 profile validation and automated tests are included.
- The manifest currently contains no approved runtime artifacts.
- No independently verified complete chain or EVROSTAR HEN payload is included.
- **Activation status: NOT ACTIVE.**

## Research status note — 2026-12-26

Public sources are inconsistent about firmware 14.05. ConsoleMods describes an unstable WebKit implementation, while the WebKitty compatibility table does not list a complete tested userland/kernel chain for 14.05. GoldHEN payload support must not be confused with availability of a public jailbreak chain.

References:
- https://consolemods.org/wiki/PS4:Getting_Started
- https://github.com/ArabPixel/WebKitty
- https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/

**Decision:** continue independent UI, profile, diagnostics, artifact-verification and test work. Do not bundle unlicensed/private exploit material or claim that EVROSTAR HEN is active.
