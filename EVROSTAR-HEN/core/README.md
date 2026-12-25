# EVROSTAR HEN Core

Version: 0.1.0

This module is the project's non-privileged core: it validates the declared
PS4 Slim 14.05 research profile and evaluates metadata readiness.

It does **not** implement a jailbreak, exploit, kernel operation, syscall,
payload download, executable loader, or HEN activation.

## API

- `validateProfile({ consoleModel, firmware })`
- `evaluateReleaseGate({ profile, stages })`

The release gate always returns `launchAllowed: false` and `henActive: false`
until a separately reviewed and independently verified console-side release
process exists.

## Tests

Run with Node.js 18 or newer:

```sh
node --test core/evrostar-core.test.js
```
