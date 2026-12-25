# EVROSTAR HEN — third-party source intake checklist (PS4 14.05)

Use this checklist for every proposed WebKit, kernel, HEN loader, or payload component. A GitHub URL or a successful browser diagnostic is not approval.

## A. Provenance and permission

- [ ] Exact repository owner and canonical source URL recorded.
- [ ] Immutable commit SHA recorded; do not rely on a moving branch or release tag alone.
- [ ] LICENSE file located and reviewed for the exact files being used.
- [ ] Redistribution, modification, and bundling rights are explicit.
- [ ] If the source is private disclosure, embargoed, or permission is unclear: reject and do not copy.
- [ ] Original author and required notices are preserved.

## B. Completeness and dependencies

- [ ] Every referenced file, font, binary, script, and submodule exists at the pinned revision.
- [ ] All dependencies are inventoried and pinned to immutable versions.
- [ ] No undocumented download, remote script, CDN, or runtime dependency is required.
- [ ] Build instructions reproduce the same output from a clean environment.
- [ ] No secrets, credentials, or private test data are present.

## C. Security and privacy review

- [ ] No unexpected telemetry, beacon, upload, or third-party logging endpoint.
- [ ] Network requests are documented and limited to necessary, trusted endpoints.
- [ ] No hidden auto-run behavior; the user sees what will execute and explicitly starts it.
- [ ] Failure paths do not falsely report success or leave the console in an unknown state.
- [ ] Recovery/reboot behavior and known limitations are documented.
- [ ] Static review completed before any hardware test.

## D. Target and chain compatibility

- [ ] Exact target is PS4 Slim / system software 14.05.
- [ ] WebKit/userland component has independently reproducible 14.05 evidence.
- [ ] Kernel component has independently reproducible 14.05 evidence and documented privilege result.
- [ ] HEN loader accepts the actual output/contract of the preceding stages.
- [ ] Payload/loader explicitly supports 14.05; support is not inferred from another firmware.
- [ ] Full chain has been tested end-to-end on the target hardware.

## E. Artifact integrity and release decision

For each approved artifact, record:
- Component name and stage.
- Canonical source URL and immutable commit.
- License/permission evidence.
- Dependency list and build instructions.
- SHA-256 digest of the exact distributed file.
- Target firmware and hardware test evidence.
- Reviewer, review date, and known limitations.

**Decision rule:** any unchecked permission, provenance, completeness, privacy, compatibility, or hardware-evidence item means REJECT / NOT INTEGRATED. Do not add the artifact to `manifest.json`, do not enable launch, and do not claim HEN is active.

## Current project decision

As of 2026-12-25, EVROSTAR remains **RESEARCH ONLY** for PS4 Slim 14.05. The approved artifact list is empty and launch remains disabled. This checklist is process documentation; it does not itself validate or authorize any exploit.
