# EVROSTAR HEN — chain integration contract (PS4 14.05)

**Current release state: RESEARCH ONLY.** This document defines interfaces and release gates. It is not an exploit and does not grant kernel privilege.

## Stage A — WebKit userland

Required evidence before integration:
- Public source repository and immutable commit.
- Explicit license or written permission to redistribute.
- Every required asset present in the same pinned release.
- Static review of allocation/lifetime assumptions, cleanup paths, and browser crash behavior.
- Reproducible test evidence for PS4 14.05, not merely browser API availability.

Output contract:
- A documented success/failure result.
- No network transmission of user data or logs.
- No automatic retry loop.
- No claim of kernel access.

## Stage B — kernel stage

Required evidence before integration:
- Public, permission-cleared source for the exact target firmware.
- Full dependency and build instructions.
- Independent review of privilege transition, cleanup, and failure recovery.
- Reproducible evidence that the expected privilege state was reached on the target firmware.

Output contract:
- A narrow, documented status result for the next stage.
- No persistence changes.
- No hidden telemetry or remote command channel.

Private responsible-disclosure material is not an acceptable dependency and must not be copied, mirrored, or redistributed.

## Stage C — HEN loader and payload

Required evidence before integration:
- Loader source and license/permission.
- Official or maintainer-confirmed payload build for the exact firmware.
- Compatibility evidence for the kernel-stage output and loader ABI.
- SHA-256 hashes and immutable release identifiers.
- A safe failure path that leaves the console recoverable.

Output contract:
- Explicit loaded, unsupported, or failed result.
- The UI must never infer activation from a browser-side message.
- HEN activation must be confirmed by console-side evidence.

## Manifest policy

Until all three stages pass review:
- release_status remains research-only.
- launch_allowed remains false.
- artifacts remains empty.
- The launch UI remains disabled.

For any future approved artifact, record its exact stage, firmware range, source URL, immutable revision, license/permission basis, SHA-256, dependencies, and test evidence. Unknown or missing fields mean reject.

## Current project result

- Stage A: candidate references exist, but a complete, licensed, dependency-complete implementation has not been approved.
- Stage B: no permission-cleared public kernel implementation has been approved; private disclosure material is excluded.
- Stage C: no complete, confirmed 14.05-compatible loader chain has been approved.

**Result: 0/3 release stages approved.** This is a genuine implementation gate, not a claim that the browser diagnostics are failing.
