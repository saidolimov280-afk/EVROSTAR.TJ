# Loader-stage adapter — PS4 Slim 14.05

This is an EVROSTAR interface contract, not a GoldHEN loader or payload.

It currently:
- rejects a console/firmware mismatch;
- rejects any unapproved artifact;
- reports not-integrated when no approved loader exists;
- never executes binaries or claims HEN activation.

Run tests from repository root:

```sh
node --test EVROSTAR-HEN/loader/loader-stage.test.js
```

A real loader requires explicit redistribution permission, exact firmware compatibility confirmation from its maintainer, pinned source/release, SHA-256, independent review, and repeatable console-side validation. Browser success messages are not proof of HEN activation.
