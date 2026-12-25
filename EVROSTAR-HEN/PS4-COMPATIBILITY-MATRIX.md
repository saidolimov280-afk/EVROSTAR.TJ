# EVROSTAR HEN — PS4 compatibility plan

Updated: 2026-12-25

## Target hardware

EVROSTAR HEN is intended to support all retail PS4 hardware families:
- PS4 Fat
- PS4 Slim
- PS4 Pro

The console model is not enough to determine jailbreak compatibility. The decisive input is the exact System Software version, and sometimes hardware revision-specific behavior. The same firmware exploit path may apply across several models, but this must be verified rather than assumed.

## Current user test device

- Model: PS4 Slim
- System Software: 14.05
- Browser: EVROSTAR page opened; safe JavaScript diagnostics ran successfully.
- Kernel exploit: not tested
- HEN payload: not loaded
- Jailbreak status: not confirmed

## Firmware coverage in the current selector

The current selector lists firmware versions from 9.00 through 14.05. A listed version means only that the UI can record the version; it does not mean EVROSTAR supports or can jailbreak it.

## Release matrix

| Hardware | Firmware | EVROSTAR status |
|---|---|---|
| Fat / Slim / Pro | 9.00–14.05 | Research / compatibility not yet independently validated |
| Slim | 14.05 | Browser diagnostics passed; exploit chain and HEN not tested |

## Requirements before enabling a launch button

For every supported firmware path:
1. Identify the exact public source repository and immutable commit.
2. Check the source license and redistribution permission.
3. Verify that the userland entry point and kernel exploit are compatible with the exact firmware.
4. Verify the HEN payload version separately.
5. Review the loader and error/recovery behavior.
6. Test on real hardware, recording model, firmware, repeatability, and sanitized logs.
7. Enable the matching launch option only after the complete chain has been reproduced.

## Safety

- Do not update or downgrade a test console to chase compatibility.
- Do not execute payloads from unknown hosts.
- Do not treat browser diagnostics or a success message on a webpage as proof that HEN is active.
- Never publish private-disclosure exploit material or code without redistribution permission.

**Current release status: no firmware/model combination is marked as a verified EVROSTAR HEN release.**


## Research update — 2026-12-25

For 14.05, public documentation now lists a WebKit userland implementation reported working on 14.05. The separately listed PF_ROUTE kernel implementation points to a private responsible-disclosure repository whose README prohibits redistribution before coordination. A separate 14.04 MSG_PEEK chain is marked patched on 14.05. Therefore 14.05 is still **not an EVROSTAR-supported HEN release**.

The project targets Fat, Slim, and Pro, but no all-model claim is made until each relevant firmware chain and hardware behavior is tested. The user's PS4 Slim 14.05 has only passed page loading and harmless browser diagnostics.


## Verification note — 2026-12-25

Community posts and videos have recently claimed a public 14.05 jailbreak. Their extracted links do not identify a verifiable source repository or reproducible full chain. This is not enough to change the EVROSTAR status. Keep 14.05 marked **not verified** until a public, licensed, complete chain and GoldHEN load are independently reproduced on physical hardware.


## New upstream candidate — audit required (2026-12-25)

A public 14.05 implementation page has been located at https://github.com/zecoxao/zecoxao.github.io/blob/main/exlpo/index.html. The PS4 Developer Wiki lists 14.05 WebKit implementations and a 14.05 PF_ROUTE kernel lead. This materially advances research, but source provenance, redistribution license, dependencies, remote payloads, and reproducible HEN activation still require review. No EVROSTAR release is marked supported until these checks and a physical test pass.

## New host review — 2026-12-25

A newly posted community claim links to https://mansoor0x.github.io/exlpo/ and its source repository https://github.com/mansoor0x/exlpo. Static review found that the repository's complete tree lacks the required `f.ttf` file requested by `index.html`; the page auto-starts its exploit routine, hides its controls, and sends logs to a same-origin `/result` endpoint. No recognized license or redistribution permission was found. The source was not executed.

This candidate is **not approved for EVROSTAR use** and must not be opened on the user's PS4. It does not change the matrix: PS4 Slim 14.05 remains research-only until a complete, permission-cleared chain is independently reproduced on hardware.


## 14.05 status reconciliation — 2026-12-25

**EVROSTAR status: NOT VERIFIED / RESEARCH ONLY.** The detailed ConsoleMods Exploit Chart explicitly reports no public userland and no public kernel exploit for 14.05, despite a separate Getting Started page's less-specific statement about an unstable WebKit implementation. A GoldHEN v2.4b19.2 report lists 14.05 payload support but repeats the developer's warning that no public jailbreak is available. A Reddit claim links a host whose reviewed source has unresolved missing-asset, automatic-execution, logging, and licensing issues. The private iHaiDeeZ disclosure package is root-only and excludes HEN loading.

Do not mark 14.05 as supported based on API availability or GoldHEN payload compatibility alone. Support requires a complete, licensed, reproducible userland + kernel + loader chain and physical-console verification.


## Corrected 14.05 research status — 2026-12-25

The detailed PS4 Developer Wiki lists a WebKit UAF implementation marked working on 14.05 and a PF_ROUTE kernel information-leak implementation marked working on 14.05. The WebKit list links to a public zecoxao source tree; the PF_ROUTE link points to iHaiDeeZ/1405KEX. The latter README explicitly labels its package private responsible-disclosure and excludes HEN/GoldHEN loading. The public WebKit tree still needs exact-revision, dependency, and license review.

Therefore the matrix should distinguish **technical candidates listed** from **EVROSTAR integration approved**. 14.05 has documented research leads, but EVROSTAR is still NOT VERIFIED / RESEARCH ONLY because a lawful complete chain and HEN loader have not been established and tested on the target console.
