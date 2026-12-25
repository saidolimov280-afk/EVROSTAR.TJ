# EVROSTAR HEN — Research log (PS4 14.05)

Last reviewed: 2026-12-25

## Current technical assessment

The project must keep three separate layers distinct:

- WebKit/browser userland entry point.
- Kernel privilege escalation / kernel exploit.
- HEN payload (for example, GoldHEN).

A WebKit bug or proof-of-concept does not by itself provide kernel execution and does not mean HEN can be loaded.

## Findings to verify

1. PS4 Dev Wiki Vulnerabilities page lists a WebKit FontCascadeFonts use-after-free affecting firmware range ?6.00?-14.05, credits Vitor Roriz and ShiroKlein, with an implementation entry dated 2026-12-23 and a report of working on 14.05. Treat this as a userland lead only until the exact source, commit, and repeatable test are reviewed.
2. ConsoleMods PS4 Exploit Chart currently reports no public userland or kernel exploit for 14.05. This conflicts with the newer WebKit implementation note, so source code and reproducible testing must be checked rather than assuming the chart is fully updated.
3. GoldHEN v2.4b19.2 changelog mentions 14.05 support, but its release warning says there is no public jailbreak at the moment. Payload compatibility is not an exploit chain.
4. A third-party host may claim 14.05 support, but host statistics and successful-run claims are not independent proof. EVROSTAR must not rebrand third-party code as its own.

## Next engineering tasks

- [ ] Obtain and inspect the exact WebKit implementation source and commit.
- [ ] Identify whether it only achieves browser-process code execution or provides any kernel primitive.
- [ ] Find a separately published, compatible kernel exploit for 14.05, if one exists.
- [ ] Review license, attribution, and build instructions before incorporating any external code.
- [ ] Build a non-destructive diagnostic page that reports browser environment and logs errors; it must not claim jailbreak success.
- [ ] Only build a payload loader after a verified, compatible exploit chain is available.
- [ ] Test on physical PS4 14.05 and publish hashes, logs, model, and repeatability results.

## Safety / release gate

Do not run unknown binaries or payloads from unverified hosts. Do not update or downgrade the test console as part of this work. Do not display “HEN active” unless the console confirms that the payload actually loaded.

## Status

**Research only. No verified EVROSTAR exploit chain for PS4 14.05 yet.**
