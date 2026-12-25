# EVROSTAR HEN — current status for PS4 14.05

Last checked: 2026-12-25

## Test console

- Console family: PS4 Slim (user-confirmed)
- Console name shown in System Information: `PS4-884` (a configurable name, not the factory CUH model)
- System software: **14.05**
- Exact CUH model: not identified; not required for the current browser-diagnostic work

## Browser checks reported by the user

| Check | User-reported result |
|---|---|
| Browser opens EVROSTAR page | Yes |
| JavaScript | Works |
| Canvas 2D | Works |
| WebAssembly | Unavailable |
| WebGL | Unavailable |
| Cookies | Enabled |
| Network / online | Yes |
| Screen resolution | 1920 × 1080 |
| On-page report display and selection | Works |
| Copy report | Works |
| TXT download on PS4 | Rejected by PS4 as unsupported |

These are browser/UI observations only. They do not prove WebKit exploitation, kernel access, or HEN activation.

## Research status

- PS4 Developer Wiki lists a FontCascadeFonts WebKit issue affecting PS4 up to 14.05 and a ShiroKlein implementation marked as working on 14.05.
- The same wiki lists a PF_ROUTE kernel information-leak path marked as working on 14.05.
- The linked iHaiDeeZ/1405KEX material is explicitly private responsible-disclosure material. It must not be copied, mirrored, embedded, or redistributed without authorization.
- MSG_PEEK is listed as patched on 14.05; a 14.04 implementation is not a 14.05 solution.
- The official GoldHEN Releases page currently lists v2.4b18 as its latest formal release, with published firmware support through 11.00.
- GoldHEN maintainer SiSTR0 publicly mentioned a v2.4b19 build in an official GitHub issue on 2026-12-20, but that discussion concerned a PS4 13.04 plugin-manager issue and does not confirm 14.05 support.
- A secondary report describes a v2.4b19.2 14.05 hotfix but repeats the warning that there was no public jailbreak at that time. This is a payload-side claim, not proof of a complete public 14.05 exploit chain.

## Release decision

**Status: RESEARCH ONLY**

EVROSTAR does **not** currently provide a verified, permission-cleared, reproducible public exploit chain and HEN loader for PS4 Slim 14.05. The launch control must remain disabled.

Do not:
- Update or downgrade the console for this project.
- Run payloads from unknown hosts.
- Install unofficial packages as part of browser diagnostics.
- Treat a webpage success message as proof that HEN is active.

## Next gates

1. Identify a public source repository with clear licensing or written redistribution permission.
2. Verify the complete dependency list, immutable source revision, and payload provenance.
3. Establish that the userland, kernel, and HEN-loader stages are mutually compatible with 14.05.
4. Review the code and failure/recovery behavior before any real-console test.
5. Require repeatable console-side evidence before enabling launch or claiming support.

## References

- PS4 Developer Wiki: https://www.psdevwiki.com/ps4/Vulnerabilities
- Official GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases
- iHaiDeeZ disclosure README (status/scope only): https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md
- Secondary GoldHEN v2.4b19.2 report: https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/
- Conflicting community guide: https://www.consolemodding.it/en/blogs/guide/ps5-ps4-jailbreak-firmware-list

## New community host review — 2026-12-25

A Reddit post dated 2026-12-24 links a claimed 14.05 WebKit jailbreak:
- Community post: https://www.reddit.com/r/ps4homebrew/comments/1ysfe7j/ps4_1405_jailbreak_released/
- Host: https://mansoor0x.github.io/exlpo/
- Source: https://github.com/mansoor0x/exlpo

The source was inspected statically through GitHub; it was not executed. The repository snapshot contains `index.html`, `goldhen.bin`, `netlify-hud.js`, and `rpc_worker.js`, but no `f.ttf` even though the page synchronously requests that file. The page auto-starts its exploit routine, hides its controls, and transmits run logs to a same-origin `/result` endpoint using `navigator.sendBeacon`. No README or recognized LICENSE file was found, and redistribution permission was not established.

This is a serious research lead, but **not approved for EVROSTAR use**. The missing required asset, automatic privileged exploit execution, log transmission, absent license/permission, and lack of independently reproducible testing mean the user should not open this host on their PS4. This review does not prove the exploit is false or malicious; it means its completeness, safety, privacy, permissions, and reliability are not established.

**Project status remains RESEARCH ONLY.** EVROSTAR launch remains disabled.


## Browser API retest — 2026-12-25

On the target PS4 Slim / system software 14.05, the user reported **“Доступен” (Available)** for all six read-only browser API checks: BigInt, FontFace API, document.fonts, Web Worker, DataView BigInt read/write methods, and navigator.sendBeacon.

This improves the browser capability picture for static compatibility research, but does not prove that the reported candidate exploit works, that kernel privilege can be obtained, or that a HEN loader is compatible. No third-party host or payload was run. EVROSTAR remains **RESEARCH ONLY** and the launch control remains disabled.


## Reconciliation of conflicting 14.05 jailbreak reports — 2026-12-25

A fresh source check found that current community references conflict, so broad search snippets must not be treated as proof of a working public jailbreak:

- ConsoleMods' detailed PS4 Exploit Chart explicitly lists **no public userland exploit and no public kernel exploit for 14.05** (page edited 2026-12-24): https://consolemods.org/wiki/PS4:Exploit_Chart
- A separate ConsoleMods Getting Started page says 14.05 has an unstable WebKit implementation, but gives no implementation/source details on that line: https://consolemods.org/wiki/PS4:How_to_Hack_your_PS4
- A 2026-12-22 report of GoldHEN v2.4b19.2 reproduces the developer warning: “No public jailbreak at the moment”; it describes GoldHEN payload-side firmware support, not a full exploit chain: https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/
- A Reddit post dated 2026-12-24 claims a public WebKit jailbreak, but the linked host's source audit already found a missing requested font asset, automatic exploit execution, log transmission, no recognized license, and no established redistribution permission.
- The separate iHaiDeeZ/1405KEX repository identifies itself as private responsible-disclosure material; it is root-only and explicitly excludes HEN/GoldHEN loading.

**EVROSTAR conclusion:** no complete, public, permission-cleared, independently reproducible 14.05 userland + kernel + HEN-loader chain has been established for this project. The six user-confirmed browser APIs are capability checks only. Keep the launch control disabled; do not ask the user to run third-party hosts or payloads.


## Technical-source correction and implementation roadmap — 2026-12-25

A later detailed review of the current PS4 Developer Wiki found that its Vulnerabilities page lists a WebKit UAF implementation for PS4 14.05 (ShiroKlein; a shortened reimplementation is linked to zecoxao) and a PF_ROUTE kernel information-leak implementation marked working on 14.05. This corrects the earlier broad statement that no userland candidate was listed.

However, the PF_ROUTE implementation link resolves to iHaiDeeZ/1405KEX, whose README explicitly labels the package private responsible-disclosure and prohibits publication/redistribution pending vendor coordination. It also states that HEN/GoldHEN loading is out of scope and the HEN module is an inert stub. The public zecoxao source still requires fixed-revision, dependency, and license/permission review. GoldHEN payload compatibility does not supply the missing lawful loader chain.

A practical implementation roadmap has been added: `IMPLEMENTATION-ROADMAP-14.05.md`. EVROSTAR can continue building its own front end, manifest, integrity checks, and fail-closed behavior now. Do not enable launch or claim HEN works until the complete, permission-cleared chain and loader are independently verified on hardware.


## Fail-closed manifest and integrity check — 2026-12-25

Added `manifest.json` with an explicit `research-only` status, `launch_allowed: false`, and an empty approved-artifact list. Both the project page and standalone page now fetch this manifest, compare its SHA-256 against a pinned digest, validate its schema and fail closed if the manifest is missing, changed, malformed, or lists unapproved artifacts.

This is an integrity/configuration safeguard, not a cryptographic signature or proof of exploit safety. No exploit, kernel, or HEN payload is included or executed. The launch control remains disabled. The PS4 browser must be used to verify that its Fetch and Web Crypto implementations support this check.


## Additional WebKit candidate source audit — 2026-12-25

A static inspection was made of `zecoxao/zecoxao.github.io`, path `exlpo/index.html` (blob SHA `ddf41c9b9174da702a6a89f3cb91318cb7db4a7b`). The page identifies itself as a PS4 14.05 WebKit page, carries a `© mansoor0x` footer, and requests a relative `f.ttf` asset. No README or LICENSE was found at the inspected `exlpo/` paths; provenance, complete dependencies, and redistribution permission are not established. Static inspection shows an exploitation routine, not a harmless diagnostic. It was not executed. EVROSTAR does not approve, copy, embed, or recommend running it. Detailed findings are recorded in `WEBKIT-CANDIDATE-AUDIT-14.05.md`. The manifest remains empty and launch remains disabled.


## Additional browser capability diagnostics — 2026-12-25

Both EVROSTAR pages now report four additional read-only browser capabilities: Fetch API, Web Crypto SHA-256, URL API, and TextDecoder. These checks help distinguish a missing manifest URL from a browser API limitation. They do not attempt exploitation or send diagnostic data.


## Physical PS4 browser retest: Fetch, Web Crypto, URL, TextDecoder — 2026-12-25

A user-supplied photograph shows the diagnostic page displayed in the PS4 browser UI. It reports Fetch API, Web Crypto SHA-256, URL API, and TextDecoder as available. It also shows JavaScript working, BigInt/FontFace/document.fonts/Web Worker/DataView BigInt/sendBeacon available, WebAssembly unavailable, WebGL unavailable, screen 1920 × 1080, viewport 1540 × 754, cookies enabled, and online status.

This verifies browser capability reporting on the target console, including the APIs needed by the current manifest check. It does not verify exploit execution, kernel access, payload loading, or HEN activation. The manifest remains an integrity/configuration safeguard only. EVROSTAR remains research-only; launch stays disabled.


## Automated repository release gate added — 2026-12-25

Added `.github/workflows/evrostar-release-gate.yml` to run the metadata-only verifier on relevant pushes, pull requests, and manual dispatch. The workflow requests read-only repository permissions and does not execute or download exploit/payload files.

The verifier and current repository contents were statically cross-checked:
- Manifest SHA-256 matches the pinned browser digest.
- Main and standalone pages are byte-for-byte identical.
- Both pages include the pinned digest and fail-closed launch check.
- Manifest remains `research-only`, `launch_allowed: false`, with an empty artifact list.

The GitHub Actions workflow has been added but its hosted run result has not yet been observed. This is repository configuration validation only, not a console exploit or HEN test.


## GitHub Actions release-gate run — 2026-12-25

The first push-triggered run of `EVROSTAR HEN safe release gate` completed successfully.

- Workflow run: https://github.com/saidolimov280-afk/EVROSTAR.TJ/actions/runs/51781423225
- Job: `verify-research-only-config`
- Result: `success`
- Steps completed successfully: checkout, Node.js setup, and `node EVROSTAR-HEN/tools/verify-release.mjs`.

This confirms the repository metadata checks pass: manifest digest/schema, disabled launch policy, empty artifact list, and synchronized browser pages. It does not test or activate a PS4 exploit, kernel stage, HEN loader, or payload.


## Fresh public-chain status check — 2026-12-25

A fresh review of the current ConsoleMods PS4 Exploit Chart shows its 14.05 row explicitly states:
- No public userland exploit exists for the recent/latest firmware.
- No public kernel exploit exists for 14.05.
- The recommendation is to wait rather than run an incomplete chain.

Reference: https://consolemods.org/wiki/PS4:Exploit_Chart (14.05 row; page states last edited 2026-12-24).

This is consistent with the GoldHEN project's public issue discussion that GoldHEN requires a public userland + kernel exploit chain; GoldHEN itself is a payload/HEN layer, not the exploit chain. Reference: https://github.com/GoldHEN/GoldHEN/issues/461.

Some community posts and commercial pages claim 14.05 support, but those claims conflict with the exploit chart and the previously audited candidate sources. A GoldHEN payload version number or compatibility claim does not prove a public exploit chain exists. No unverified host is approved for EVROSTAR.

**Decision for EVROSTAR:** do not fabricate a working HEN or enable launch. The project has no verified, permission-cleared, public 14.05 userland + kernel chain. Keep `launch_allowed: false`, keep the artifact list empty, and do not ask the user to execute third-party exploit pages. The browser diagnostics and CI passing status only validate the web page and repository metadata.


## Reconciliation after fresh PS4 Developer Wiki review — 2026-12-25

A fresh review of the live PS4 Developer Wiki adds important nuance to earlier status notes:

- The Wiki lists a WebKit `FontCascadeFonts` UAF implementation by ShiroKlein as working on PS4 14.05, with a separate shortened reimplementation by zecoxao also listed for 14.05.
- The Wiki lists a PF_ROUTE routing-socket kernel implementation by ShiroKlein as working on PS4 14.05.
- The linked `iHaiDeeZ/1405KEX` package remains explicitly marked private responsible-disclosure material. Its README documents root-only results and says HEN/GoldHEN loading is outside scope; it must not be copied, mirrored, or redistributed without permission.
- ConsoleMods' current Exploit Chart still says no public userland or kernel exploit for 14.05. Thus public community references are inconsistent: the Developer Wiki records implementations, while the chart classifies the firmware as lacking a public complete jailbreak.

References:
- PS4 Developer Wiki, WebKit 14.05 entries: https://www.psdevwiki.com/ps4/Vulnerabilities (FontCascadeFonts section).
- PS4 Developer Wiki, PF_ROUTE 14.05 entry: same page, Kernel section.
- ConsoleMods Exploit Chart: https://consolemods.org/wiki/PS4:Exploit_Chart
- Private disclosure package README: https://github.com/iHaiDeeZ/1405KEX

EVROSTAR decision:
- Do not claim that no technical 14.05 exploit leads exist; the Wiki lists both userland and kernel implementations.
- Do not claim a public, permission-cleared, complete HEN chain exists either. The cited kernel package is private disclosure material, and its documented output is root-only rather than HEN.
- Do not integrate or redistribute that private package. Do not run it on the user's console.
- Keep the EVROSTAR manifest empty and `launch_allowed: false` until maintainers can use components with clear permission, complete dependencies, a verified loader, and reproducible hardware results.


## Follow-up CI verification and source intake gate — 2026-12-25

The latest push-triggered workflows for commit `61099e20d2b20eb14e88666c0c827c701c5c9848` were checked directly:

- EVROSTAR HEN safe release gate: **success**. The job completed the manifest/fail-closed verifier and all four adapter/chain test suites (kernel, loader, WebKit, combined chain).
- Repository Tests workflow: **success**. The headless-browser/app tests and Firestore security-rules tests both completed successfully.

Added `SOURCE-INTAKE-CHECKLIST-14.05.md` and linked it from the implementation roadmap. It defines mandatory source permission, dependency, privacy, target compatibility, SHA-256, and hardware-evidence checks before any third-party artifact can be approved.

These CI results validate repository tests and research-only release controls. They do not validate a PS4 exploit, kernel privilege, HEN payload, or activation on the console. The manifest remains empty; launch remains disabled.


## Validation plan published — 2026-12-25

Added `PS4-14.05-VALIDATION-PLAN.md` and linked it from both the main EVROSTAR page and standalone PS4 page. The plan separates browser capability checks from userland execution, kernel access, loader handoff, and actual HEN activation. It requires source permission, immutable revisions, dependency review, integrity hashes, and repeatable hardware evidence before any release.

A fresh ConsoleMods Getting Started page now describes 14.05 as having an unstable WebKit implementation; it does not establish a complete public kernel-to-HEN chain. The PS4 Developer Wiki lists a 14.05 PF_ROUTE kernel implementation, but the linked iHaiDeeZ package explicitly identifies itself as private responsible-disclosure material and prohibits publication/redistribution pending coordination. These references therefore do not authorize EVROSTAR to bundle that kernel package.

References:
- https://consolemods.org/wiki/PS4:Getting_Started
- https://www.psdevwiki.com/ps4/Vulnerabilities
- https://github.com/iHaiDeeZ/1405KEX

The main and standalone pages remain intended to be byte-for-byte identical. Manifest remains research-only, empty, and launch-disabled. No exploit or payload was added or executed.


## Chain Block and local audit chain added — 2026-12-25

Added:
- `chain/chain-block.js`: combines the WebKit, Kernel, and Loader readiness contracts into ordered link statuses. It never executes exploit code and always reports launch disabled / HEN inactive.
- `chain/chain-block.test.js`: checks the three links remain blocked for the current 14.05 target and for a mismatched firmware.
- `blockchain/audit-chain.js`: a local in-memory SHA-256 append-only event chain with integrity verification; it makes no network requests.
- `blockchain/audit-chain.test.js` and README documentation.

The release-gate workflow now runs both new test suites. The local audit chain is a tamper-evident project log prototype, not a decentralized blockchain or cryptocurrency, and it does not approve or validate exploit binaries. EVROSTAR remains research-only; no actual jailbreak chain or HEN payload has been added.

## Release-gate follow-up — 2026-12-25

The push-triggered release-gate run for commit `0652818f2f86d4c4999080bd8aba88d6223f4e6d` failed at the page-sync check: at that run's checkout, `EVROSTAR-HEN/index.html` and `ps4-hen.html` differed. The remaining release-gate test steps were skipped. The separate repository Tests workflow for that commit completed successfully.

A fresh read of the current default-branch copies now returns the same blob SHA for both pages (`81582799a4d916bf9a567b17c14e67b5d01f0527`, 20,379 bytes each), so the current copies are synchronized. This is a repository-state check; it does not establish that the previously failed run passed. The release gate must be run again on a new commit to verify the synchronized state.

EVROSTAR remains **RESEARCH ONLY**. The manifest remains empty and `launch_allowed: false`; no exploit, kernel chain, or HEN loader is activated or approved.

## Fresh 14.05 source audit — 2026-12-25

A new check of the PS4 Developer Wiki identifies a more specific 14.05 WebKit candidate than the earlier notes:

- `CSSSegmentedFontFace::fontRanges()` use-after-free, with a shortened reimplementation attributed to zecoxao and a ShiroKlein implementation marked working on PS4 14.05. The Wiki describes the PoC as depending on a separate `f.ttf` font asset. This is a research lead, not permission to copy or ship the implementation.
- The Wiki also lists a PF_ROUTE routing-socket information-leak/kernel implementation for 14.05, attributed to ShiroKlein and confirmed as affecting 14.05.
- The linked kernel disclosure repository `iHaiDeeZ/1405KEX` explicitly labels its package private responsible-disclosure material and says not to publish or redistribute it before coordination with the vendor/program. Its README states that HEN/GoldHEN loading is excluded and replaced by an inert stub. EVROSTAR must not copy, mirror, bundle, or execute that package.
- SiSTRo's GoldHEN v2.4b19.2 beta description explicitly says 14.05 support was added to help exploit developers even though no public exploits existed, and says the author does not have an exploit. Therefore this is a payload-side target build, not a jailbreak entry point.

References:
- PS4 Developer Wiki WebKit and kernel entries: https://www.psdevwiki.com/ps4/Vulnerabilities
- Private disclosure README (status/scope only): https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md
- GoldHEN v2.4b19.2 maintainer note: https://ko-fi.com/s/547f448f40
- Conflicting community exploit chart: https://consolemods.org/wiki/PS4:Exploit_Chart

### EVROSTAR decision

The research now identifies a possible 14.05 userland candidate, a kernel vulnerability lead, and a GoldHEN payload build. It does **not** provide EVROSTAR with a permission-cleared, public, complete, reproducible chain. The kernel implementation is explicitly private-disclosure material, and the GoldHEN author says there is no public exploit. Do not enable launch or tell the user to run the private disclosure host. Continue with independent, original development only where it does not reuse restricted code, and require lawful source access and repeatable real-console validation before release.

## Exliation 14.05 candidate review — 2026-12-25

A live review of https://ps4.exliation.dev/ found a newly advertised browser-based 14.05 chain. The page describes an "exile" entry followed by a kernel stage, then loads ExliHEN v2.4b19.3 by default or official GoldHEN v2.4b19.3 as a stock-payload test. It also exposes diagnostic modes for high maps and prefill. The page states that 14.05 attempts may retry automatically and that the exploit is unstable.

Important verification limits:
- The page is a live, dynamically updated host. At the time of this review its visible run counter read 0/0 and its recent-runs table was empty; an earlier indexed snapshot showed historical aggregate counters. These changing counters are not independent evidence of reproducible success.
- The host does not expose a linked source repository or a clear license/redistribution grant in the inspected page. It credits code to SiSTRo and modifications to exliation, but this does not establish permission to copy or rehost the exploit.
- The browser page is designed to execute an exploit and send payloads to the console. It has not been executed or independently audited by EVROSTAR.
- The PS4 Developer Wiki independently lists a WebKit FontCascadeFonts UAF implementation marked working on 14.05, but that does not verify this particular host's full kernel chain or loader.
- A separate private 14.05 disclosure package remains explicitly restricted and is not a permissible source for EVROSTAR integration.

References:
- Exliation live PS4 page and instructions: https://ps4.exliation.dev/
- PS4 Developer Wiki: https://www.psdevwiki.com/ps4/Vulnerabilities
- GoldHEN v2.4b19.2 warning / payload scope: https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/
- Private disclosure scope: https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md

### Decision

Exliation is a concrete new research lead, not yet an approved EVROSTAR dependency. Do not copy its code, rehost its payloads, or claim its run counters prove success. Because its page executes privileged exploit code and the complete source, license, and payload provenance are not independently available in this review, EVROSTAR will not automatically launch it on the user's console. The EVROSTAR manifest remains empty and `launch_allowed: false` pending source/permission review and reproducible console-side evidence.



## Exliation live recheck and CI confirmation — 2026-12-25

A fresh live fetch of https://ps4.exliation.dev/ now shows the page advertising PS4 14.05 support and the following path: browser-based "exile" entry, kernel stage, then ExliHEN v2.4b19.3 by default or official GoldHEN v2.4b19.3 as a stock-payload test. The page describes automatic retries (up to five attempts) for 14.05 and says only one page should run at a time.

The same live page reports 1,699 of 3,326 finished runs loaded (3,575 total runs; 1,627 failed; 249 no result) and its recent-run table includes 14.05 attempts with "No result" and failures before the kernel stage. These are host-reported aggregate community telemetry, not independently verified success rates or proof that this user's console will work. The host does not expose a linked source repository or clear redistribution license in the inspected page. EVROSTAR has not executed or audited its exploit code or payloads.

References:
- Live host and current instructions/telemetry: https://ps4.exliation.dev/
- Alternate indexed view: https://ps4.exliation.dev/?view=ps4

### CI confirmation for the latest recorded commit

GitHub Actions for commit `0fdd86d158360ec5c90739c37615c1210adeb0f3` were checked directly:
- EVROSTAR HEN safe release gate, run #45: **success**.
- Repository Tests, run #290: **success**.

These validate the repository's safe-release configuration and automated tests only. They do not run an exploit on a PS4 or prove kernel/HEN activation.

### Decision

The Exliation page is now a more substantial public 14.05 candidate than the earlier static snapshot suggested, but the code provenance, license/permission, and complete exploit/payload chain remain unaudited by EVROSTAR. The host-reported telemetry includes failures and unknown outcomes. Do not automatically launch privileged third-party code or mirror it into EVROSTAR. Keep the manifest empty and `launch_allowed: false` until the implementation and permissions can be reviewed and the exact 14.05 chain is reproducibly validated on hardware.


## User-reported PS4 14.05 Exliation test — 2026-12-25

The user supplied a photograph of the PS4 browser displaying the Exliation 14.05 loader page at `http://ps4.exliation.dev/fw1405/index.html?via=exile&hen=exlihen1405`. The visible result states:
- `Run stopped — restart the console before another run`.
- `Failed at step 5 of 8: Kernel race`.
- `No result after 120 seconds. The exploit may have stalled; restart the console before trying again.`
- The technical log repeatedly reports no new chain output while waiting in step 5 (Kernel race), followed by `RUN-FAILED`.

### Interpretation

This is a user-reported failed attempt at the kernel-race stage. It is not evidence of kernel privilege, payload delivery, or HEN activation. The photograph does not establish why the race failed; possible causes cannot be distinguished from this screenshot alone. No further attempt should be made in the same console session after the host's explicit instruction to restart.

### Safe next action

Follow the page's instruction to restart the PS4 before any further attempt. Do not repeatedly retry in the same session, change firmware, or treat the WebKit progress indicator as proof that HEN is active. After reboot, first check the PS4 home screen/system state for an actual HEN/GoldHEN confirmation; if absent, record the next attempt's complete error output rather than claiming success.

**EVROSTAR status remains RESEARCH ONLY.** Manifest remains empty and `launch_allowed: false`. This test did not activate HEN.


## Second user-reported PS4 14.05 Exliation test — GoldHEN payload selection — 2026-12-25

The user supplied a second photograph of the Exliation page, this time with the URL query selecting `hen=goldhen1405` and the page showing payload `goldhen_v2.4b19.3.bin`.

Visible result:
- `Run stopped — restart the console before another run`.
- `Failed at step 7 of 8: Kernel patches`.
- The progress row shows Firmware, WebKit UAF, Memory R/W, Worker rigs, Kernel race, and Kernel R/W marked complete; failure occurs at Kernel patches.
- The error panel reports `TypeError: undefined is not an object (evaluating 'call.args')`, with stack references in the hosted page at `index.html:876:43`, `1129:32`, and `1106:63`.
- The log shows `WORKER-ERR` followed by `RUN-FAILED`.
- The page itself says the homebrew loader normally runs once per boot and instructs restarting the console before trying again.

### Interpretation

This attempt progressed farther in the page's displayed stages than the prior screenshot, but it still failed before successful completion. The JavaScript TypeError indicates an undefined value was accessed while evaluating `call.args` in the hosted page. The screenshot alone cannot establish whether the kernel patch was applied, whether any privileged state remains, or whether the GoldHEN payload was delivered. It is not evidence of HEN activation.

### Safe action

Follow the host's instruction and restart the PS4 before any new run. Do not start another attempt in the current boot session. Do not infer that selecting the GoldHEN payload makes the exploit chain compatible or successful. Preserve the screenshot and error text for source-level diagnosis.

**EVROSTAR remains RESEARCH ONLY.** No exploit or payload has been integrated. The manifest remains empty and `launch_allowed: false`.


## Repeated user report: Exliation stops again at step 7 — 2026-12-25

The user reports that after another attempt, the Exliation 14.05 flow again stopped at step 7 of 8 (Kernel patches). The prior photographed step-7 failure showed `TypeError: undefined is not an object (evaluating 'call.args')` and `WORKER-ERR` / `RUN-FAILED`. No new screenshot or fresh technical log accompanied this repeated report, so it is not yet confirmed that the exact same exception recurred.

Interpretation: repeated failure at the same stage suggests a reproducible problem or incompatibility in the hosted kernel-patching/worker path, but the cause cannot be determined from the stage number alone. It does not prove that kernel patches were applied or that GoldHEN loaded. Stop repeated attempts for now; do not keep retrying the same page/flow. Request the latest full error panel/log if further diagnosis is needed.

EVROSTAR remains research-only; no payload integrated; manifest empty; `launch_allowed: false`.


## Full review after repeated user-reported failures — 2026-12-25

### Repository and CI state

- Current project manifest still declares `research-only`, `launch_allowed: false`, and `artifacts: []`.
- Both browser pages were last confirmed byte-for-byte synchronized at blob SHA `a86e30011c2db6ccb167b487e3e99f74e504d08a` after the external Exliation link was added.
- GitHub Actions for commit `fd8f93bf1aa148e06bb9f80080f98ecf96f2363d` completed successfully: repository Tests run #296 and EVROSTAR HEN safe release gate run #51.
- These checks validate repository tests and fail-closed metadata only; they do not validate or activate a PS4 exploit.

### Repeated console symptoms reported by the user

- One Exliation run stopped at step 5/8, Kernel race, after a 120-second timeout.
- A later run with the GoldHEN 14.05 payload selection reached step 7/8, Kernel patches, then failed with `TypeError: undefined is not an object (evaluating 'call.args')`, plus `WORKER-ERR` and `RUN-FAILED`.
- The user reports the same step-7 stop occurred again.
- During a later attempt, the PS4 browser displayed an insufficient-free-memory error while the Exliation page was at step 2/8, WebKit UAF.
- Restarting the console and clearing browser cookies/site data did not resolve the Exliation memory error. The user clarified that the memory error occurs on Exliation, not on the EVROSTAR page.

### Fresh public-source review

- The live Exliation page currently advertises 14.05, says it retries up to five attempts, and identifies ExliHEN v2.4b19.3 as the 14.05 default while offering official GoldHEN v2.4b19.3 as a stock-payload test. It also describes the chain as exile entry followed by a kernel stage. This is the host's own claim, not an independent validation.
- A separate current page view/search result displays a different default payload version (ExliHEN v2.4b18.14) and documents other add-on components. This inconsistency means the page's selected payload/version can vary by view or deployment state; record the exact URL and selected payload for each test.
- The host still does not provide an independently reviewed, immutable complete source snapshot and clear permission for EVROSTAR to copy/rehost its exploit chain. Do not embed or redistribute it.
- The PS4 Developer Wiki currently contains a 14.05 WebKit/kernel research lead, while the separate ConsoleMods Exploit Chart continues to describe no public complete userland+kernel jailbreak for 14.05. The kernel repository cited by the Wiki identifies itself as private responsible-disclosure material. A vulnerability lead is not the same as a public, permission-cleared, reproducible HEN chain.

### Technical assessment of the user's failures

- Step 5 timeout is a failure in the host's kernel-race stage; the screenshot does not identify the root cause.
- Step 7 `call.args` TypeError is a JavaScript-side exception in the host's worker/kernel-patching path. It suggests an undefined/missing argument in that execution path, but the screenshot alone cannot prove whether kernel patches were applied or why the argument was missing.
- The insufficient-memory message during WebKit UAF indicates the browser could not allocate enough memory for that attempt. Restart and cookie/site-data clearing did not fix it for this user. Repeated attempts may continue to destabilize or crash the browser/console session.
- No screenshot or evidence shows a confirmed HEN notification, GoldHEN settings item, or successful post-reboot HEN state. Therefore HEN activation is **not confirmed**.

### Decision and next step

Stop further Exliation attempts for now. Do not delete PS4 users, initialize the console, change firmware, or keep retrying the same host. There is not enough verified source information to patch the third-party host's `call.args` failure from EVROSTAR, and EVROSTAR does not own that code. Continue only with source-level review if an authoritative, complete source revision and permission are supplied by its maintainers. Keep EVROSTAR manifest empty and launch disabled.



## New public-claim review — 2026-12-25 (evening)

A fresh web review found additional community claims about PS4 14.05, but they do not yet establish a safe, reproducible EVROSTAR integration:

- A Reddit post dated 2026-12-24 claims a public WebKit jailbreak and links to a third-party host. This is a community claim, not a verified source release.
- A GBAtemp discussion includes user reports that the `mansoor0x/exlpo` page can work after many attempts, while another post describes a 14.05 kernel exploit with no HEN attached and warns that it is unstable. These are anecdotal reports; they do not supply a permission-cleared, complete source chain.
- ConsoleMods' current Exploit Chart continues to classify 14.05 as having no public userland + kernel jailbreak. Its current FAQ describes implemented support through 14.02 and separately discusses 14.04, but does not establish a 14.05 chain.
- The official GoldHEN GitHub Releases page still lists v2.4b18 as its latest formal release and lists firmware support through 11.00. Community claims about v2.4b19.x or a 14.05-specific payload must not be confused with an official, independently verified complete jailbreak chain.
- A separate commercial/community guide claims 14.05 support with GoldHEN v2.4b19.2, but this conflicts with the exploit chart and official release information and does not provide sufficient source provenance for EVROSTAR adoption.

References checked:
- https://consolemods.org/wiki/PS4:Exploit_Chart
- https://consolemods.org/wiki/PS4:FAQ
- https://github.com/GoldHEN/GoldHEN/releases
- https://www.reddit.com/r/ps4homebrew/comments/1ysfe7j/ps4_1405_jailbreak_released/
- https://gbatemp.net/threads/ps4-exploit-guide.497858/page-1452
- https://www.consolemodding.it/en/blogs/guide/ps5-ps4-jailbreak-firmware-list

### EVROSTAR decision

These reports justify continuing source monitoring, not activating the launch path. The user's own earlier tests of Exliation repeatedly failed at Kernel race, Kernel patches (`call.args` / `WORKER-ERR`), and WebKit memory allocation. The user also reported that rebooting and clearing browser data did not resolve the memory failure. Do not ask the user to repeat those attempts.

Keep `manifest.json` at `research-only`, `launch_allowed: false`, and `artifacts: []`. Do not copy third-party exploit code, private disclosure code, or binaries into EVROSTAR without verified source provenance and permission. No HEN activation has been established on the target PS4 Slim 14.05.



## New AGPL-licensed 14.05 candidate discovered — 2026-12-25

A public repository was found and statically inspected:
- https://github.com/X-F1REBALL-X/ps4-jb
- Inspected revision: `e915ba6cf3de1d0d8a9713b8817471a61e7a8512`
- Repository includes an AGPL-3.0 license and claims a PS4 9.00–14.05 WebKit/kernel host with GoldHEN v2.4b19.3 for 14.05.
- Static inspection covered the README, license, 14.05 page, cache manifest, main JavaScript, worker, kernel-stage files, and HEN-loader stage.
- The code is a real exploit chain, not a diagnostic page. It was not executed and has not been independently reproduced by EVROSTAR.
- The inspected JavaScript sends diagnostic events to a same-origin `/t` endpoint; the 14.05 path does not use the quiet flag identified in one 14.04 path. The upstream UI also contains auto-start/soft-retry behavior.
- The cache manifest lists additional 14.05 assets including a font, worker, and GoldHEN binary. Their individual provenance and license terms still need review. AGPL on the repository does not by itself establish the terms of every bundled third-party binary.
- Upstream attributions must be retained; EVROSTAR must not claim authorship.

Detailed review: [CANDIDATE-REVIEW-X-F1REBALL-14.05.md](./CANDIDATE-REVIEW-X-F1REBALL-14.05.md).

### Updated assessment

This is a promising, substantially more complete public candidate than the earlier incomplete WebKit-only page. It may provide a path to a full 14.05 chain, but it is not yet approved for EVROSTAR hosting because the bundled payload/assets, telemetry, retry behavior, and exact PS4 Slim reproducibility have not all been verified. No source or binary has been copied or executed.

Keep the manifest empty, `release_status: research-only`, and `launch_allowed: false` until those checks pass. The user's previous memory-allocation and worker errors are a reason not to ask for repeated blind attempts.
