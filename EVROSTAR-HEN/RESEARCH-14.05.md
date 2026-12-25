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


## Update: source audit (2026-12-25)

### Newly found 14.05 leads

- PS4 Dev Wiki now lists a WebKit use-after-free affecting PS4 14.05 and identifies a ShiroKlein implementation. It also lists a separate PF_ROUTE kernel information-leak / exploit implementation for 14.05. These are research leads, not proof that EVROSTAR has a working HEN.
- The wiki's implementation links point to public GitHub material, but every source must be checked for licensing, scope, firmware offsets, and reproducibility before reuse.
- A separate repository, `iHaiDeeZ/1405KEX`, describes a 14.05 WebKit-to-kernel-root chain. Its README explicitly labels the package private responsible-disclosure material, says not to publish or redistribute before coordination, and says HEN/GoldHEN loading is out of scope: its HEN shellcode is an inert stub. EVROSTAR will not copy or redistribute that package.
- The GoldHEN release note mentioning 14.05 is not sufficient evidence that a compatible public loader chain is ready.

### EVROSTAR changes made

- The 14.05 page no longer forwards users to the unverified third-party host.
- The 14.05 launch action is disabled until a compatible, permission-cleared chain and HEN loader are verified.
- The page now distinguishes research status from an actual HEN-active state.

### Decision / next gate

**Current status: research leads exist, but EVROSTAR HEN is not yet integrated or validated on a PS4 Pro.**

Next work:
1. Audit only publicly distributable WebKit and PF_ROUTE source repositories; record exact commit IDs and licenses.
2. Confirm whether the public pieces form a compatible chain on firmware 14.05, without using private-disclosure material.
3. Check GoldHEN's official 14.05 payload compatibility separately from the exploit chain.
4. Prepare a harmless browser/environment diagnostic and test procedure for the user's PS4 Pro.
5. Only enable a launch control after code review, repeatable test evidence, and explicit permission to redistribute all incorporated components.

### Sources

- PS4 Dev Wiki, Vulnerabilities: https://www.psdevwiki.com/ps4/Vulnerabilities
- PS4 Dev Wiki, WebKit bugs: https://www.psdevwiki.com/ps4/WebKit_Bugs
- 1405KEX disclosure README (reviewed for scope only; do not redistribute): https://github.com/iHaiDeeZ/1405KEX
- GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases
