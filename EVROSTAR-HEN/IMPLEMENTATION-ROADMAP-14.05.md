# EVROSTAR HEN — implementation roadmap for PS4 14.05

**Target:** PS4 Slim, system software 14.05 (user-confirmed).
**Goal:** a genuinely working, reproducible HEN entry flow branded EVROSTAR.
**Current release state:** research and safe front-end only. No working HEN is included yet.

## Important source correction (2026-12-25)

The PS4 Developer Wiki currently lists:
- A WebKit use-after-free implementation for PS4 14.05, credited to ShiroKlein, with a separate shortened reimplementation by zecoxao. The wiki marks it as working on 14.05.
- A PF_ROUTE kernel information-leak implementation for PS4 14.05, credited to ShiroKlein and linked to the iHaiDeeZ/1405KEX disclosure repository.

References:
- https://www.psdevwiki.com/ps4/Vulnerabilities (WebKit section and Kernel section)
- https://github.com/zecoxao/zecoxao.github.io/tree/main/exlpo
- https://github.com/iHaiDeeZ/1405KEX

The linked iHaiDeeZ repository README labels its material **private responsible-disclosure** and explicitly says not to publish or redistribute before coordination with the vendor/program. It also says HEN/GoldHEN loading is out of scope and the HEN shellcode module is an inert stub. EVROSTAR must not copy, mirror, embed, or distribute this material without written permission.

The public zecoxao repository is accessible for source review, but no clear license/redistribution permission has yet been verified for the relevant exploit files. Do not assume that public visibility grants permission to copy or ship them.

GoldHEN's public README documents the HEN features and warns that its BinLoader is experimental. A 14.05 payload compatibility claim is not itself an exploit chain or a loader. GoldHEN project source is currently private according to its README.
- https://github.com/GoldHEN/GoldHEN

## Required engineering work

### 1. EVROSTAR front end — safe work we can build now
- Keep the EVROSTAR brand, firmware selector, browser diagnostics, and truthful status display.
- Add a versioned manifest for each component: name, source URL, exact revision, license/permission, SHA-256, supported firmware, and test result.
- Verify downloaded file hashes before any future handoff.
- Fail closed: missing files, hash mismatch, unsupported firmware, or unknown component must never show success.
- Keep diagnostic reports local; do not transmit them to third-party endpoints.

### 2. WebKit entry component — blocked on source/license audit
- Review the public source at a fixed commit, not a moving branch.
- Inventory every required asset and local/remote dependency.
- Verify the source license or obtain written permission.
- Confirm the source is complete and reproducible without contacting an untrusted host.
- Do not merge exploit code into the EVROSTAR site merely because the six browser APIs are available.

### 3. Kernel privilege component — blocked on lawful public source
- The PF_ROUTE lead is documented for 14.05, but the wiki's implementation link points to private responsible-disclosure material.
- Do not use or redistribute the private PoC.
- A separate public implementation with clear license/permission and reproducible 14.05 evidence is required before integration.

### 4. HEN payload / loader
- A root-only result is not HEN. The 1405KEX README explicitly excludes HEN/GoldHEN loading.
- Obtain a lawful, documented HEN payload/loader compatible with 14.05, including immutable source revision and SHA-256.
- Confirm the handoff contract and failure behavior before adding a launch path.
- Do not claim activation based on a webpage message.

### 5. Hardware verification
- Use a controlled test console and retain a recovery plan.
- Require at least two independent successful runs on PS4 Slim 14.05, with logs that prove each stage.
- Test reboot behavior and confirm that the UI reports the actual state.
- Only then consider enabling the EVROSTAR launch control.

## User's confirmed browser test data

The user reports all six read-only browser checks as “Доступен”:
- BigInt
- FontFace API
- document.fonts
- Web Worker
- DataView BigInt methods
- navigator.sendBeacon

Earlier observations: JavaScript and Canvas 2D work; WebAssembly and WebGL unavailable; screen resolution 1920 × 1080. These are browser capability observations only and do not prove exploit execution or kernel privilege.

## Current decision

**Do not label EVROSTAR HEN as working yet.** We can build and verify the branded front end, component manifest, integrity checks, and error handling now. A genuine HEN launch remains blocked until a complete, permission-cleared WebKit + kernel + HEN-loader path is available and independently verified on the target console.

Never tell the user to open the unreviewed mansoor0x host or to run private disclosure code.


## EVROSTAR kernel adapter scaffold — 2026-12-25

Added `kernel/kernel-stage.js` as a fail-closed interface boundary and `kernel/kernel-stage.test.js` to verify target mismatch, rejection of unreviewed providers, and the absence of any privileged/activated success state. This adapter contains no exploit primitive and performs no kernel operation. The CI workflow now runs these tests. A genuine kernel implementation remains blocked on a public, permission-cleared, independently reviewed 14.05 source and reproducible hardware evidence.


## Loader-stage adapter scaffold — 2026-12-25

Added `loader/loader-stage.js` and tests. The adapter rejects mismatched targets and unapproved artifacts, reports `not-integrated` when no approved loader exists, and deliberately cannot report HEN as active. CI now runs the loader tests alongside the kernel adapter tests. This is interface/test scaffolding only; no GoldHEN binary or loader code is included.


## Source intake and review gate — 2026-12-25

Added [SOURCE-INTAKE-CHECKLIST-14.05.md](./SOURCE-INTAKE-CHECKLIST-14.05.md). Every proposed WebKit, kernel, or loader component must now pass explicit provenance/license, dependency completeness, privacy/security, exact 14.05 compatibility, and hardware-evidence checks before it can enter the manifest. A public URL alone is not permission to redistribute. Any missing gate means reject/not integrated; the manifest remains empty and launch disabled.
 

## Console validation plan — 2026-12-25

Added [PS4-14.05-VALIDATION-PLAN.md](./PS4-14.05-VALIDATION-PLAN.md) and linked it from both EVROSTAR browser pages. It gives the user a repeatable, safe procedure for recording PS4 browser capabilities, manifest integrity, source permission, and hardware evidence. It does not run an exploit or mark any stage as integrated.
