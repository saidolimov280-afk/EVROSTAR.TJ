# WebKit 14.05 candidate — source and permission audit

Date: 2026-12-25
Target: PS4 Slim, system software 14.05
Review type: static inspection only; source was not executed.

## Candidate examined

- Public repository: https://github.com/zecoxao/zecoxao.github.io
- Path inspected: `exlpo/index.html`
- File revision (blob SHA): `ddf41c9b9174da702a6a89f3cb91318cb7db4a7b`
- The repository is public, but the connected GitHub account has read-only access.
- The inspected page identifies itself as “webkit 14.05” and displays a `© mansoor0x` footer.
- The page synchronously requests a relative asset named `f.ttf`. No `exlpo/README.md` or `exlpo/LICENSE` was found at the inspected repository paths. The required font asset was not established as present by this inspection.

## Findings

1. The file is not a harmless browser feature test. It contains a staged WebKit exploitation routine and memory-manipulation logic. It must not be run as part of ordinary diagnostics.
2. The required `f.ttf` dependency is fetched at runtime. A missing or mismatched asset makes the page incomplete; do not substitute a font from an unrelated source.
3. No clear license or written permission to copy, modify, embed, or redistribute this implementation was established.
4. The repository path and the page's own `© mansoor0x` attribution do not, by themselves, establish authorship, provenance, or redistribution rights.
5. The review was static only. It does not prove the exploit works on the user's console, and no attempt was made to execute it.

## EVROSTAR decision

**NOT APPROVED FOR INTEGRATION.**

- Do not copy or embed this source into EVROSTAR.
- Do not ask the user to open the candidate host or run this file.
- Do not add an exploit artifact to `manifest.json`.
- Keep `release_status` as `research-only`, `launch_allowed` as `false`, and the approved artifact list empty.

## Conditions to reconsider

- Obtain an authoritative source repository and immutable revision.
- Obtain a clear license or written permission covering the intended use and redistribution.
- Obtain and verify every dependency, including the exact expected font asset and its provenance.
- Perform independent code review and controlled testing by the project maintainers before any console-side use.
- Establish a compatible, authorized kernel stage and HEN loader separately. A WebKit userland candidate alone is not a HEN.

## Related references

- PS4 Developer Wiki vulnerability index: https://www.psdevwiki.com/ps4/Vulnerabilities
- Inspected public repository path: https://github.com/zecoxao/zecoxao.github.io/tree/main/exlpo
- PS4 Slim 14.05 implementation roadmap: https://github.com/saidolimov280-afk/EVROSTAR.TJ/blob/main/EVROSTAR-HEN/IMPLEMENTATION-ROADMAP-14.05.md
