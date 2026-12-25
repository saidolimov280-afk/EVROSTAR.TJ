# EVROSTAR HEN — pinned 14.05 candidate dependency inventory

Review date: 2026-12-25
Upstream: https://github.com/X-F1REBALL-X/ps4-jb
Pinned revision: `e915ba6cf3de1d0d8a9713b8817471a61e7a8512`
Method: GitHub tree and text-file inspection only. No binary was downloaded or executed; no payload was copied into EVROSTAR.

## Scope and key finding

The upstream 14.05 AppCache manifest explicitly lists four resources for its 14.05 page: `index.html`, `f.ttf`, `goldhen.bin`, and `rpc_worker.js`. The root host AppCache lists additional JavaScript files, a worker, a payload binary, and the 14.05 page/assets. The repository tree also contains the supporting source files listed below.

A Git object SHA is **not** a SHA-256 digest of the file. The Git blob identifiers below are recorded only to pin the exact upstream objects; required SHA-256 verification remains outstanding for binary and font assets.

## 14.05 AppCache resources

| Path | Bytes | Git blob ID | Type | Review |
|---|---:|---|---|---|
| `host/1405/index.html` | 151,966 | `7e9c2b691f5f827f2b1b92e4d26a3f0ca6346e75` | HTML | Source inspected; contains the 14.05 page |
| `host/1405/f.ttf` | 32,768 | `5c220bd43ede2ac789cf833579d4ab67fde1ee96` | Font binary | Origin/license and SHA-256 not verified |
| `host/1405/goldhen.bin` | 326,808 | `d8eb2335d60cdf3aabfad89c27c0ce0a207daef2` | Payload binary | Exact release provenance, license and SHA-256 not verified |
| `host/1405/rpc_worker.js` | 5,339 | `899c7aefe4ed215106147bee0201536553008d95` | JavaScript worker | Source requires separate full review |

## Other files in the pinned repository tree

| Path | Bytes | Git blob ID | Review status |
|---|---:|---|---|
| `host/index.html` | 44,229 | `0ae22410067d04c7888c18348340ae6807671c96` | Source not yet fully reviewed |
| `host/js/chain_afunix.js` | 1,253,008 | `5cfb69919c057fcc69084635200f2b3dfd25bc43` | Large bundled JS; provenance and full audit pending |
| `host/js/core.js` | 40,998 | `5106f81879633c6451238d1c09dec2d727fbcc05` | Source review pending |
| `host/js/int64.js` | 2,548 | `ee8d9e6c7e8d4538449fb5eec02062c4fc64e0ef` | Source review pending |
| `host/js/jb.js` | 112,919 | `b4ae01dbf9123690370dcb5892605b9c51f2bccb` | Telemetry/retry review noted; full review pending |
| `host/js/mem.js` | 26,853 | `96ea2232f930f61edf39cbdd02d07363679090cb` | Source review pending |
| `host/js/ps4_offsets.js` | 27,782 | `8d1713f3c32dbd97e04da7542fe625dd9e963024` | Source review pending |
| `host/js/rpc_worker.js` | 7,629 | `2a23e737049c7474770ba190124f953e26043d26` | Source review pending |
| `host/js/stages/01_fire_bh.js` | 238,413 | `73edda6c2c17382eebb3c6d8f38933589ec371fc` | Source review pending |
| `host/js/stages/02_hen_def.js` | 13,560 | `d55c2c0de051449b7599edb408897154bcdc30d6` | Source review pending |
| `host/src/kernel.js` | 18,888 | `7ed533fc984ce755d24142ba84d55f52345d21b7` | Source review pending |
| `host/src/lapse.js` | 35,972 | `289efdcf5028fbdd65ac552ea17f6157dc282ed5` | Source review pending |
| `host/src/main.js` | 2,653 | `f9e4b0fadff2acf8348b4bd8f13e48ef925f3d3c` | Loader sequence inspected; starts automatically unless explicitly disabled |
| `host/src/misc.js` | 12,651 | `7c56359e50850db527b308fd30cb61b7e13d56f2` | Source review pending |
| `host/src/ps4/afterglow.js` | 9,435 | `f689172f01410e25654d6add52db6390022cf191` | Source review pending |
| `host/src/ps4/impl.js` | 39,302 | `4afe6267325b723d3289887a93f29e8765ac5f05` | Source review pending |
| `host/src/ps4/payload.bin` | 324,984 | `5ae778eea3534561184863c19c32f20d0ff57fae` | Binary provenance/license and SHA-256 pending |
| `host/src/thread.js` | 2,743 | `98f29310bd9be3de35dc4908961c17518705ec19` | Source review pending |
| `host/src/userland.js` | 27,419 | `63904be8dec7af896974aa05d0fdea9ede697b30` | Source review pending |
| `host/src/worker.js` | 2,061 | `ff909ce1d07a384a92bcae8caf2a27dd71ef8be3` | Source review pending |
| `host/rpc_worker.js` | 273 | `393fe04296883031f1fad8fc9d2a77f0ae273198` | Source review pending |
| `host/cache.appcache` | 467 | `8ca6f05b0b81c473aaf649bf9022c9620817e370` | Manifest inspected |
| `host/1405/cache.appcache` | 124 | `4e3d5647047a4e743917da23f3ea507f71cd0e59` | Manifest inspected |

## Source and licensing notes

- Upstream README claims PS4 9.00–14.05 support and identifies GoldHEN v2.4b19.3 for 14.05. This remains an upstream claim, not an EVROSTAR hardware test.
- The repository root declares AGPL-3.0. That does not, by itself, establish the separate license/provenance of bundled font and binary payload files.
- The pinned tree has no per-file provenance manifest for the listed binaries in the inspected materials.
- The 14.05 HTML references its AppCache manifest. The root manifest also includes a broader set of executable scripts and a separate binary payload; therefore checking only the 14.05 manifest would be incomplete.
- The inspected `host/src/main.js` loads misc, PS4 implementation, userland and kernel modules, then runs automatically unless `window.__wobAutoStart === false`. Do not auto-run an unapproved third-party chain in EVROSTAR.

## Decision

**NOT APPROVED FOR IMPORT OR RELEASE.** This inventory improves visibility into the candidate's dependency surface but does not clear any binary or asset for redistribution. Do not mirror, bundle, execute, or add these files to the EVROSTAR artifact manifest yet.

## Remaining gates

1. Establish file-by-file authorship and license/permission for `f.ttf`, `goldhen.bin`, and `payload.bin`.
2. Obtain independently computed SHA-256 values from exact downloaded bytes, and record them in a provenance manifest.
3. Review all referenced scripts and worker files for remote requests, telemetry, auto-start, retry loops, and failure handling.
4. Confirm AGPL-3.0 compliance for any modified network-hosted version, including corresponding source and notices.
5. Keep console validation separate: PS4 Slim 14.05 must be tested by an authorized, reproducible procedure before claiming a working HEN.

## References

- Pinned upstream tree: https://github.com/X-F1REBALL-X/ps4-jb/tree/e915ba6cf3de1d0d8a9713b8817471a61e7a8512
- 14.05 AppCache: https://github.com/X-F1REBALL-X/ps4-jb/blob/e915ba6cf3de1d0d8a9713b8817471a61e7a8512/host/1405/cache.appcache
- Root AppCache: https://github.com/X-F1REBALL-X/ps4-jb/blob/e915ba6cf3de1d0d8a9713b8817471a61e7a8512/host/cache.appcache
- README: https://github.com/X-F1REBALL-X/ps4-jb/blob/e915ba6cf3de1d0d8a9713b8817471a61e7a8512/README.md
- License: https://github.com/X-F1REBALL-X/ps4-jb/blob/e915ba6cf3de1d0d8a9713b8817471a61e7a8512/LICENSE
