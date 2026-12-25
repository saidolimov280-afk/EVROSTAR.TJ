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


## Follow-up static inventory (2026-12-25)

The upstream directory was checked through the repository's recursive Git tree, not just the page source. The `exlpo/` directory contains exactly these four files:

| File | Git blob SHA | Size |
|---|---|---:|
| `index.html` | `ddf41c9b9174da702a6a89f3cb91318cb7db4a7b` | 126,819 bytes |
| `goldhen.bin` | `959451f0a2d482d00b2ca0790a549235ea7e57a7` | 326,584 bytes |
| `netlify-hud.js` | `2b926a4a0b1c49432cd66b73ebbd25c68a93196b` | 36,372 bytes |
| `rpc_worker.js` | `899c7aefe4ed215106147bee0201536553008d95` | 5,339 bytes |

### Dependency and completeness findings

- `index.html` synchronously requests `f.ttf` as a font asset.
- The full recursive repository tree contains no file named `f.ttf`; the `exlpo/` directory listing also does not contain it. This is an unresolved required asset and means the checked-in directory is not a self-contained copy of all files requested by the page.
- The page requests `goldhen.bin` and starts `rpc_worker.js`. These are executable exploit/payload components, not passive documentation.
- The page's CSS explicitly hides the HEN button and payload selector in the inspected source. This is another reason not to assume the current checked-in page is a ready-to-run release.
- The worker source contains memory access and control-flow machinery. It was inspected statically only; it was not run.
- The repository metadata did not provide a recognized license, and no root or `exlpo/` LICENSE file was found in the recursive tree.
- `netlify-hud.js` contains Netlify service links; its presence should be treated as an additional deployment dependency to review, not copied automatically.

### Updated decision

The candidate is **not approved for EVROSTAR integration**. The missing `f.ttf`, unverified binary provenance, absent recognized license, hidden launch UI, and lack of independent PS4 Slim 14.05 results all remain blockers. Do not mirror, embed, or execute it. Ask the upstream author for a complete asset manifest, licensing/permission, immutable release commit, and reproducible test evidence before reconsidering.
