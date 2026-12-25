# EVROSTAR HEN — 14.05 chain research update

Review date: 2026-12-25
Target: PS4 Slim, system software 14.05
Scope: public-source and release-permission review. No exploit was executed on a console.

## New public userland finding

The PS4 Developer Wiki now lists two WebKit userland implementations marked as working on PS4 14.05:

- `CSSSegmentedFontFace::fontRanges()`, shortened reimplementation credited to zecoxao (2026-12-24): https://github.com/zecoxao/zecoxao.github.io/blob/main/exlpo/index.html
- `FontCascadeFonts` use-after-free, implementation credited to ShiroKlein (2026-12-23): linked from https://www.psdevwiki.com/ps4/Vulnerabilities

The wiki describes these as userland/WebKit primitives. They do not, by themselves, establish kernel privilege or GoldHEN activation.

## Kernel-stage finding and restriction

The same wiki lists a PF_ROUTE kernel information-leak implementation for PS4 14.05 credited to ShiroKlein (2026-12-23). The currently surfaced repository `iHaiDeeZ/1405KEX` identifies itself as private responsible-disclosure material and says not to publish or redistribute before coordination. Its README also says HEN/GoldHEN assets are excluded and the HEN shellcode is an inert stub.

Therefore EVROSTAR must not copy, mirror, embed, or redistribute that package. Public visibility of a repository does not override its explicit handling restriction.

## Full-chain candidate

`X-F1REBALL-X/ps4-jb` README currently claims PS4 9.00–14.05 support and GoldHEN v2.4b19.3 for 14.05:
https://github.com/X-F1REBALL-X/ps4-jb

This is a complete upstream-host claim and merits a fresh static audit. It is not yet an EVROSTAR-verified result. Its README and bundled dependencies must be checked at an immutable commit; all assets need individual provenance, redistribution terms, hashes, telemetry review, and failure-path review. Prior EVROSTAR review found automatic start/telemetry behavior and unresolved binary/font provenance in the candidate.

## Current integration decision

| Stage | Current evidence | EVROSTAR decision |
|---|---|---|
| WebKit userland | Public 14.05 implementations are listed as working | Audit source, license, exact commit and dependencies |
| Kernel | PF_ROUTE lead exists, but surfaced implementation is marked private disclosure | Do not copy or redistribute; find an authorized public implementation or obtain permission |
| Loader / GoldHEN | Upstream host claims a 14.05 loader path | Audit exact payload, ABI, license, hashes and source before considering integration |
| Console proof | User's browser/profile checks passed; no console-side HEN activation evidence | Not tested |

## Next engineering actions

1. Audit the public zecoxao WebKit source for exact revision, license, external requests, required font/assets, and whether it is only userland.
2. Audit the X-F1REBALL full-host candidate at a pinned commit, including every 14.05 script, worker, font and binary. Do not auto-run it on the user's console.
3. Do not use the private `1405KEX` disclosure package as a kernel-stage dependency.
4. Keep the EVROSTAR manifest fail-closed until a permission-cleared kernel stage and GoldHEN loader are verified.
5. Only claim HEN activation after console-side confirmation, not a browser progress bar or HTTP response.

## Release gate remains unchanged

- `release_status: research-only`
- `launch_allowed: false`
- `artifacts: []`

This update supersedes the earlier statement that no public 14.05 WebKit implementation had been located. It does not claim that a complete, permission-cleared EVROSTAR chain is ready.
