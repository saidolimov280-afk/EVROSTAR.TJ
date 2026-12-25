# EVROSTAR HEN — X-F1REBALL candidate audit (14.05)

Date: 2026-12-25
Target: PS4 Slim / firmware 14.05
Audited upstream revision: `e915ba6cf3de1d0d8a9713b8817471a61e7a8512`
Upstream: https://github.com/X-F1REBALL-X/ps4-jb/tree/e915ba6cf3de1d0d8a9713b8817471a61e7a8512

## Summary

The upstream repository is a substantial, real jailbreak-host implementation and its README claims 14.05 support with GoldHEN v2.4b19.3. The pinned revision is the current `master` tip observed during this audit (commit timestamp 2026-12-25 00:22:14 UTC). The commit is unsigned.

This audit is static. No code was run and no file was sent to the user's console. The candidate is **not approved for EVROSTAR deployment yet**.

## Confirmed from source

- Root repository includes GNU AGPL-3.0 license text.
- The 14.05 AppCache lists `1405/index.html`, `1405/f.ttf`, `1405/goldhen.bin`, and `1405/rpc_worker.js`, alongside shared scripts and binaries.
- `host/src/main.js` runs the chain automatically unless `window.__wobAutoStart === false`.
- `host/js/jb.js` contains a telemetry helper that POSTs diagnostic tag/detail fields to same-origin `/t`. The quiet flag shown in this file is specific to a 14.04 query condition; the 14.05 route is not covered by that condition.
- The README describes online and offline caching behavior and claims 14.05 GoldHEN v2.4b19.3 support.

## Release blockers

1. **Binary/font provenance:** The AppCache includes a font and binary payloads. Root AGPL-3.0 does not independently establish the copyright, license, or redistribution permission for each bundled binary/font. Individual provenance and terms remain unverified.
2. **Integrity:** No independently computed SHA-256 values for the exact downloaded 14.05 assets have been recorded in EVROSTAR's manifest.
3. **Telemetry:** The 14.05 path can send diagnostic events to `/t`. EVROSTAR's policy requires no network transmission of user data/logs. The upstream implementation must not be mirrored or embedded until this is disabled or explicitly approved and documented.
4. **Automatic execution/retries:** The upstream entry point auto-starts by default. Retry and recovery behavior must be reviewed against the user's prior worker/memory failures before any console test.
5. **Hardware evidence:** No independent repeatable test on this user's PS4 Slim 14.05 has been recorded. Upstream README claims are not EVROSTAR test evidence.
6. **Commit authenticity:** The observed tip commit is unsigned. This does not prove maliciousness, but means the source is not cryptographically signed by its maintainer.

## Integration decision

**Do not copy, mirror, or enable the upstream host as EVROSTAR HEN at this time.** Preserve its attribution and use it as an audit reference. A safe integration would require asset-by-asset permission/provenance, exact hashes, telemetry removal or explicit opt-in, controlled start behavior, complete dependency review, and console-side proof.

The private-disclosure `iHaiDeeZ/1405KEX` package is not a substitute for an authorized kernel stage and remains excluded from EVROSTAR.

## Next steps

- Obtain written confirmation or upstream documentation for the 14.05 font and binary payload licenses/provenance.
- Request or locate an authorized, public kernel-stage implementation suitable for 14.05; do not reuse private responsible-disclosure material.
- Review every script and dependency at the pinned commit and record exact hashes before packaging.
- Keep the EVROSTAR launch control disabled until all stages pass and a PS4 Slim hardware test confirms activation.

## Manifest status

Unchanged and fail-closed:
- `release_status: research-only`
- `launch_allowed: false`
- `artifacts: []`
