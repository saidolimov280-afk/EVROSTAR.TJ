# EVROSTAR HEN — safe release gate

Target: PS4 Slim / system software 14.05
Current state: **RESEARCH ONLY — launch disabled**

## Run the repository metadata check

From the repository root, with Node.js installed:

```sh
node EVROSTAR-HEN/tools/verify-release.mjs
```

The script checks:

- The exact SHA-256 digest of `EVROSTAR-HEN/manifest.json`.
- Manifest schema and project identity.
- `release_status` remains `research-only`.
- `launch_allowed` remains `false`.
- The approved artifact list remains empty.
- Diagnostic exfiltration remains explicitly disabled.
- Both browser pages pin the same manifest digest and contain the fail-closed checks.
- The main and standalone pages remain byte-for-byte synchronized.

The script uses only Node.js built-in modules. It does not download, execute, or approve exploit, kernel, or HEN payload files.

## What a PASS means

A PASS means only that repository metadata and the fail-closed front-end configuration match the current research-only policy. It does **not** mean a WebKit exploit works, kernel privilege is available, GoldHEN can be loaded, or HEN is active.

## Required gates before a real release

1. A complete, reproducible userland-to-kernel chain for the exact 14.05 target.
2. Clear source provenance and written redistribution permission for every third-party component.
3. A separately verified, compatible HEN loader and payload with published integrity hashes.
4. Independent review and repeatable hardware tests, including reboot verification.
5. Recovery instructions and known limitations.
6. Only after all gates pass may the manifest and launch policy be reconsidered.

Private responsible-disclosure material and source without established permission must not be copied, mirrored, or embedded.
