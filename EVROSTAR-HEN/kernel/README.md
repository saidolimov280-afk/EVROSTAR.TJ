# Kernel stage adapter — PS4 Slim 14.05

This folder contains the EVROSTAR-side interface only. It is **not a kernel exploit**.

## Current behavior

`kernel-stage.js` checks the target and returns one of:
- `unsupported`: firmware/model mismatch;
- `not-integrated`: no approved kernel component exists;
- `failed`: an unreviewed provider was supplied.

It never invokes a syscall, accesses kernel memory, changes credentials, or loads a payload.

## Tests

From the repository root:

```sh
node --test EVROSTAR-HEN/kernel/kernel-stage.test.js
```

The tests prove only that the adapter rejects unsupported or unreviewed inputs. They do not test PS4 exploitation.

## Integration gate

A real implementation may be connected only after its source, license/permission, exact firmware support, dependency set, SHA-256, independent review, and repeatable hardware evidence are recorded. Until then, the manifest must remain empty and launch disabled.
