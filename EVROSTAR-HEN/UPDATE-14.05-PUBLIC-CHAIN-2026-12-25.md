# EVROSTAR HEN — 14.05 public-chain recheck

Date: 2026-12-25
Target: PS4 Slim, firmware 14.05

## New upstream evidence

The public repository https://github.com/X-F1REBALL-X/ps4-jb describes a PS4 WebKit + kernel host for firmware 9.00–14.05 and says it loads GoldHEN v2.4b19.3 on 14.05. Its README names contributors for the 14.05 exploit, host files, and GoldHEN. The repository advertises an AGPL-3.0 license.

This is materially stronger evidence than a GoldHEN payload compatibility statement: the upstream repository claims to contain a complete host path. However, a README and public source tree are not equivalent to independent reproducibility or permission to copy every bundled binary and asset.

## Important limits

- EVROSTAR's previous static audit of the pinned candidate revision found auto-start behavior and a same-origin diagnostic telemetry helper posting to /t.
- The 14.05 quiet/telemetry behavior, bundled font and binary provenance, hashes, third-party asset licensing, and repeatable PS4 Slim 14.05 behavior have not been independently verified by EVROSTAR.
- User reports from this console show repeated failures on a different host (Exliation), including kernel-race timeout, a worker argument exception, and browser memory exhaustion. Those results do not prove this separate upstream candidate will fail, but they are a reason not to run blind repeated attempts.
- The private iHaiDeeZ/1405KEX disclosure package remains out of scope and must not be copied, mirrored, or redistributed. Its README explicitly prohibits publication pending coordination and says HEN/GoldHEN loading is excluded.

## EVROSTAR decision

Do not synthesize or claim a working exploit chain from incomplete components. Do not copy third-party exploit code or payload binaries into EVROSTAR until exact revisions, dependencies, license terms, telemetry behavior, integrity hashes, and hardware compatibility are reviewed. Keep manifest.json at research-only, launch_allowed=false, and artifacts=[].

The EVROSTAR project may continue maintaining its own user interface, documentation, source-intake checks, integrity verifier, and test harness. The upstream repository must retain attribution and license notices if any future lawful integration is approved.

## Validation status

The GitHub Actions run for EVROSTAR commit 1ce6b5912fdd33cd52f9246eac51e7db1588eda4 completed successfully (run #89). This validates repository tests and fail-closed metadata only. It does not test a PS4 exploit, kernel stage, GoldHEN loader, or activation on hardware.

## References

- Public candidate: https://github.com/X-F1REBALL-X/ps4-jb
- Candidate live host: https://x-f1reball-x.github.io/ps4-jb/
- PS4 Developer Wiki: https://www.psdevwiki.com/ps4/Vulnerabilities
- Private disclosure scope (status only): https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md
