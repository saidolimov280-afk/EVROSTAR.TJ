# Upstream audit: zecoxao.github.io / exlpo

Date checked: 2026-12-25

## Candidate source
- Repository: https://github.com/zecoxao/zecoxao.github.io
- Directory: https://github.com/zecoxao/zecoxao.github.io/tree/main/exlpo
- Entry page: https://github.com/zecoxao/zecoxao.github.io/blob/main/exlpo/index.html
- Entry page blob observed: `ddf41c9b9174da702a6a89f3cb91318cb7db4a7b`
- Latest observed entry-page commit: `fa1fe7a082590de0eec4a17427cf16288c6166ec` (2026-12-24; unsigned)
- Repository metadata reports no recognized license (`license: null`).

## Files in candidate directory
| File | Observed size | Observed blob |
|---|---:|---|
| `index.html` | 126,819 bytes | `ddf41c9b9174da702a6a89f3cb91318cb7db4a7b` |
| `goldhen.bin` | 326,584 bytes | `959451f0a2d482d00b2ca0790a549235ea7e57a7` |
| `netlify-hud.js` | 36,372 bytes | `2b926a4a0b1c49432cd66b73ebbd25c68a93196b` |
| `rpc_worker.js` | 5,339 bytes | `899c7aefe4ed215106147bee0201536553008d95` |

## Static inspection findings
- The page includes the footer attribution `© mansoor0x`.
- The entry page loads local `f.ttf`, starts `rpc_worker.js`, and requests `goldhen.bin` at runtime.
- The directory listing did not show a font file, although the page requests `f.ttf`; its availability and exact bytes must be verified from the live deployment before any reproduction.
- The worker implements memory read/write primitives and an executable-pointer pivot. This is exploit code, not a harmless browser diagnostic.
- The binary payload was not executed or reverse-engineered. Its provenance, integrity, compatibility, and redistribution rights remain unverified.
- The repository metadata has no recognized license. No permission to copy, modify, host, or redistribute this material has been established.
- The latest observed commit is unsigned. This is not proof of maliciousness, but it means the commit signature does not authenticate the source.

## EVROSTAR decision
**DO NOT COPY, MIRROR, EMBED, OR RUN THESE FILES.** Do not point the EVROSTAR page at this remote exploit or payload. Keep the EVROSTAR HEN launch control disabled.

Before reconsidering this candidate, require:
1. Explicit license or written permission from every relevant copyright holder, including the `mansoor0x` attribution.
2. A complete inventory and review of every required asset, including `f.ttf` and `goldhen.bin`.
3. Independent source review and payload provenance/hash verification.
4. Repeatable, documented testing on the exact PS4 Slim 14.05 hardware without risking the user's only console.

## Status
Candidate identified; partial static audit completed; not approved for integration; no exploit has been run on the user's PS4. This audit does not establish that EVROSTAR HEN is functional.
