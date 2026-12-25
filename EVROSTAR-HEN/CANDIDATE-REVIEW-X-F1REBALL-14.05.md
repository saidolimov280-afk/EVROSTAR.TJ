# EVROSTAR HEN — third-party 14.05 candidate review

Review date: 2026-12-25
Target under consideration: PS4 Slim, firmware 14.05
Review type: static source inspection only. No exploit code or payload was executed.

## Candidate

- Repository: https://github.com/X-F1REBALL-X/ps4-jb
- Inspected revision: `e915ba6cf3de1d0d8a9713b8817471a61e7a8512`
- License file: repository `LICENSE`, GNU AGPL-3.0
- README claims a static PS4 host for firmware 9.00–14.05, with GoldHEN v2.4b19.3 selected for 14.05.
- README credits ufm42, SaudiDos, Mansour, THE GAMING MASTER (gm13j), SiSTR0 / GoldHEN team, and X-F1REBALL-X. Preserve these attributions; do not imply EVROSTAR authorship.

## Files inspected

- `README.md`
- `LICENSE`
- `host/cache.appcache`
- `host/index.html`
- `host/1405/index.html`
- `host/src/main.js`
- `host/js/jb.js`
- `host/js/rpc_worker.js`
- `host/js/stages/01_fire_bh.js`
- `host/js/stages/02_hen_def.js`
- `host/rpc_worker.js`

## Findings

1. This is a real exploit implementation, not a browser feature demo. Its source contains WebKit memory corruption, worker-assisted memory access, kernel-stage logic, and a HEN-loader path. Static inspection does not prove successful execution on the user's exact PS4 Slim.
2. The README explicitly claims 14.05 GoldHEN v2.4b19.3 support, but this is an upstream maintainer claim. It is not yet independently reproduced by EVROSTAR.
3. The cache manifest lists a 14.05 page, font, worker, and `goldhen.bin`; the actual dependency files and their individual provenance/hashes must be inventoried before bundling or mirroring.
4. In `host/js/jb.js`, the `post(tag, detail)` function sends diagnostic events by XMLHttpRequest to the same-origin `/t` endpoint. The default 14.05 path does not set the quiet flag used by one 14.04 path. This is telemetry and must be disclosed and reviewed before an EVROSTAR-hosted deployment.
5. The UI contains automatic soft-failure retry behavior and an auto-start path in `host/src/main.js` unless `window.__wobAutoStart === false`. Retry and auto-start behavior must be explicitly reviewed for the user's prior memory-allocation failures.
6. The repository declares AGPL-3.0. Any modified network-hosted version must comply with the license, including making Corresponding Source available to users and retaining notices/attributions. The license does not automatically prove that every bundled third-party payload or asset is separately covered by AGPL; each binary/asset still needs its own provenance and terms checked.
7. The upstream README notes model-specific limitations for PS4 Pro 14.04. That note does not establish PS4 Slim test results; model and firmware evidence must be kept separate.
8. The code was not executed, downloaded to the PS4, or copied into EVROSTAR.

## Decision

**PROMISING CANDIDATE — NOT YET APPROVED FOR EVROSTAR RELEASE.**

This candidate is materially more complete than the previously reviewed incomplete WebKit page: its repository includes a 14.05 host, stage files, a worker, and a GoldHEN path, and it publishes an AGPL-3.0 license. However, EVROSTAR has not yet verified every binary dependency, payload license/provenance, telemetry behavior end-to-end, or repeatable success on the user's exact PS4 Slim 14.05.

Do not add it to the approved artifact manifest or claim HEN is active yet. Keep `release_status: research-only`, `launch_allowed: false`, and `artifacts: []` until the remaining gates pass. Do not ask the user to retry Exliation; the user's prior repeated memory and worker errors remain relevant.

## References

- Candidate source: https://github.com/X-F1REBALL-X/ps4-jb/tree/e915ba6cf3de1d0d8a9713b8817471a61e7a8512
- Candidate README: https://github.com/X-F1REBALL-X/ps4-jb/blob/e915ba6cf3de1d0d8a9713b8817471a61e7a8512/README.md
- Candidate license: https://github.com/X-F1REBALL-X/ps4-jb/blob/e915ba6cf3de1d0d8a9713b8817471a61e7a8512/LICENSE
- Official GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases
