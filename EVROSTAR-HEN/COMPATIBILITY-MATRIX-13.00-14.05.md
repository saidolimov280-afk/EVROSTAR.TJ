# EVROSTAR HEN — Compatibility Matrix

**Development target:** PS4 Fat, PS4 Slim and PS4 Pro  
**Firmware target:** 13.00 through 14.05 inclusive  
**Release state:** Research only — no HEN activation is currently verified.

## Support policy

The target covers all three PS4 hardware families across the stated firmware interval. This is a target specification, not a statement that a jailbreak or HEN currently works on those combinations.

Firmware versions must be recorded exactly as shown in **Settings → System → System Information**. Do not infer support for an unlisted firmware build from a nearby version.

## Hardware-family matrix

| Hardware family | 13.00–14.05 target | Current verified result |
|---|---:|---|
| PS4 Fat | Yes | Not tested / not verified |
| PS4 Slim | Yes | 14.05 device profile reported; HEN not activated |
| PS4 Pro | Yes | Not tested / not verified |

## Firmware test record

For each console, record the exact firmware, CUH model identifier, test date, test artifact hashes, outcome, and recovery notes. A blank or untested row is **not supported** for release purposes.

| Firmware | PS4 Fat | PS4 Slim | PS4 Pro |
|---|---|---|---|
| 13.00–13.99 | Not verified | Not verified | Not verified |
| 14.00–14.05 | Not verified | Not verified | Not verified |

## Required evidence before claiming support

1. Exact console family and CUH model recorded.
2. Exact system software version recorded.
3. Source provenance and license review completed for every component.
4. SHA-256 hashes recorded for release artifacts.
5. Safe recovery procedure documented.
6. Reproducible end-to-end test completed on that exact console/firmware combination.
7. Independent review completed and release gate passed.

## Current project status

The repository currently contains the project UI, diagnostics, profile validation, manifest and documentation. It does **not** contain a verified independent WebKit-to-kernel chain or a verified EVROSTAR HEN payload.

**HEN status: NOT ACTIVE.** Launch remains disabled. Do not retry the previous kernel-freezing test or update firmware to attempt this project.
