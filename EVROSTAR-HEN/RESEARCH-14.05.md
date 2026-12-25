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


## Update: public-source review (2026-12-25)

A fresh review of the PS4 Developer Wiki identifies two distinct 14.05 leads:

- **WebKit userland:** the wiki lists a ShiroKlein implementation for the FontCascadeFonts use-after-free, reported working on PS4 14.05. A separate shortened reimplementation by zecoxao is also listed. This is browser-process/userland research, not by itself a kernel exploit or HEN loader.
- **Kernel:** the wiki lists a PF_ROUTE information-leak implementation and says it was confirmed on PS4 14.05. The linked implementation resolves to the iHaiDeeZ/1405KEX disclosure repository. Its README labels the package private responsible-disclosure material and says not to publish or redistribute before coordination. EVROSTAR will not copy, mirror, embed, or redistribute it.

The PS4 Developer Wiki also lists a distinct WebKit + MSG_PEEK kernel chain for 14.04, but its kernel bug is marked patched on 14.05. Therefore it must not be treated as the 14.05 kernel path.

**Engineering conclusion:** the public 14.05 WebKit lead is not enough to make an HEN. The potentially relevant PF_ROUTE implementation is not cleared for redistribution. No EVROSTAR 14.05 full chain + GoldHEN loader is currently approved or validated.

Sources:
- PS4 Dev Wiki, WebKit and Kernel sections: https://www.psdevwiki.com/ps4/Vulnerabilities
- Public WebKit reimplementation listed by the wiki: https://github.com/zecoxao/zecoxao.github.io
- PF_ROUTE disclosure package (reviewed for scope only; do not redistribute): https://github.com/iHaiDeeZ/1405KEX
- GoldHEN releases and 14.05 hotfix warning: https://github.com/GoldHEN/GoldHEN/releases
- ConsoleMods exploit chart: https://consolemods.org/wiki/PS4:Exploit_Chart

## Cross-model compatibility policy

Fat, Slim, and Pro are all project targets. Do not claim all-model support based only on one Slim test. For each firmware path, test at least one physical console where possible and record the exact CUH hardware revision, firmware, browser result, kernel result, payload result, and repeatability. A firmware entry in the selector is informational only and is not a supported-release claim.


## Update: claims of a public 14.05 release (2026-12-25)

A new web search surfaced social-media/community claims dated 2026-12-24 that a public 14.05 WebKit jailbreak host is available. The surfaced Reddit post does not provide a verifiable source URL in its extracted text, and a YouTube description points only to an unspecified host/Discord. These claims are not sufficient to establish source provenance, safety, licensing, firmware coverage, or a complete HEN chain.

This conflicts with:
- GoldHEN v2.4b19.2 release warning that no public jailbreak is available at the time of that release.
- The 1405KEX README, which documents a private disclosure/root-only package and explicitly excludes HEN/GoldHEN loading.
- The ConsoleMods chart, which currently does not list a confirmed public 14.05 chain.

**Decision:** do not link the EVROSTAR launch button to an unverified host and do not download or execute binaries from the social-media claims. Reassess only when an attributable public source repository, immutable commit, license/redistribution terms, complete userland + kernel chain, and reproducible GoldHEN load are available.

References reviewed:
- Community claim (Reddit, 2026-12-24): https://www.reddit.com/r/ps4homebrew/comments/1ysfe7j/ps4_1405_jailbreak_released/
- Unverified video claim (YouTube, 2026-12-23): https://www.youtube.com/watch?v=dd04YARh6S0
- GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases
- 1405KEX private disclosure README: https://github.com/iHaiDeeZ/1405KEX
- ConsoleMods exploit chart: https://consolemods.org/wiki/PS4:Exploit_Chart


## Update: additional public 14.05 implementation lead (2026-12-25)

A further source review found a public 14.05 WebKit implementation page in the zecoxao.github.io repository:
- https://github.com/zecoxao/zecoxao.github.io/blob/main/exlpo/index.html

The PS4 Developer Wiki separately lists:
- A CSSSegmentedFontFace::fontRanges() WebKit userland implementation reported working on PS4 14.05, with a shortened reimplementation by zecoxao.
- A FontCascadeFonts WebKit userland implementation reported working on PS4 14.05.
- A PF_ROUTE kernel implementation reported working on PS4 14.05, but the linked code is in the iHaiDeeZ/1405KEX private responsible-disclosure package.

The inspected zecoxao page is a substantial 14.05 exploit implementation and contains code paths labelled for kernel read/write, DCE operations, and GoldHEN integration. This is a meaningful public-source audit lead, but it is **not yet approved for EVROSTAR reuse**: authorship/provenance, complete dependency set, exact tested commit, license/redistribution permission, external downloads, and repeatable hardware results must be checked. The repository page itself carries a third-party copyright notice; absence of a clearly verified license means EVROSTAR must not copy or rehost its code.

### Immediate audit checklist
- [ ] Record the exact upstream commit SHA and all referenced assets/dependencies.
- [ ] Identify the original author(s) and obtain/verify redistribution permission.
- [ ] Audit every external URL and downloaded payload; never execute an unknown remote binary.
- [ ] Compare the upstream implementation against the wiki's 14.05 WebKit and PF_ROUTE entries.
- [ ] Review failure paths and whether the browser may crash or force a console restart.
- [ ] If the source is permission-cleared, prepare an isolated EVROSTAR-branded test branch without changing the current safe page.
- [ ] Test first on the user's PS4 Slim 14.05 and record exact results; do not claim Fat/Pro support until separately verified.

**Status remains: candidate implementation found; EVROSTAR integration and real-console HEN activation are not yet verified.**


## Update: refreshed WebKit + kernel references (2026-12-25)

A refreshed review of the PS4 Developer Wiki now explicitly lists:

- CSSSegmentedFontFace::fontRanges() WebKit UAF: a shortened PS4 14.05 reimplementation by zecoxao, marked as working on PS4 14.05.
- FontCascadeFonts WebKit UAF: a ShiroKlein implementation, marked as working on PS4 14.05.
- PF_ROUTE routing-socket information-leak/kernel path: a ShiroKlein implementation, marked as working on PS4 14.05.
- MSG_PEEK kernel UAF: marked as patched on PS4 14.05, so the 14.04 chain is not a 14.05 solution.

The FontCascadeFonts and PF_ROUTE implementation links lead to iHaiDeeZ/1405KEX. Its README identifies the package as private responsible-disclosure material and says not to publish or redistribute before coordination. It also describes its package as root-only and says HEN/GoldHEN loading is out of scope. Therefore, the wiki's technical status does not grant EVROSTAR permission to copy or distribute that package.

The CSSSegmentedFontFace shortened reimplementation is linked from zecoxao/zecoxao.github.io. Its repository has no recognized license in the repository metadata; EVROSTAR must not mirror or rehost it unless permission/licensing is clarified.

### Revised technical assessment

There are now credible, separately documented 14.05 WebKit and kernel research leads. However, the sources do not yet give EVROSTAR a permission-cleared, independently reviewed, reproducible implementation that can be integrated and distributed. The full chain and GoldHEN loader must still be validated as distinct stages.

Sources:
- PS4 Developer Wiki, vulnerabilities: https://www.psdevwiki.com/ps4/Vulnerabilities
- zecoxao WebKit implementation repository: https://github.com/zecoxao/zecoxao.github.io
- iHaiDeeZ 14.05 disclosure README: https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md
- GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases

**Current EVROSTAR status remains research-only. No exploit or payload has been run on the user's console.**


## Update: full static inventory of zecoxao/exlpo (2026-12-25)

The full recursive Git tree was checked. The `exlpo/` directory contains only `index.html`, `goldhen.bin`, `netlify-hud.js`, and `rpc_worker.js`. However, the page synchronously requests `f.ttf`, and no `f.ttf` exists anywhere in the checked repository tree. This is an unresolved asset dependency.

The page also requests a binary GoldHEN payload and launches a worker; the worker contains memory/control-flow machinery. The page source hides its HEN button and payload selector with CSS. These observations are static only; no code or payload was executed.

The repository tree contains no root or `exlpo/` LICENSE file, and repository metadata did not return a recognized license. Therefore the candidate is not permission-cleared for EVROSTAR reuse. Its binary provenance and compatibility also remain unverified.

### New status

The source is useful as a research reference but is **not a complete, verified, distributable EVROSTAR component**. Do not copy, mirror, embed, or run it. Before reconsideration, require a complete asset manifest (including the missing font), written permission/license, payload provenance and hashes, source review, and repeatable testing on PS4 Slim 14.05.

## Update: current 14.05 vulnerability matrix cross-check (2026-12-25)

The current PS4 Developer Wiki page explicitly lists:
- FontCascadeFonts WebKit use-after-free as affecting PS4 up to 14.05 and marks the ShiroKlein implementation as working on 14.05.
- PF_ROUTE routing-socket information leak as affecting PS4 up to 14.05 and marks the ShiroKlein implementation as working on 14.05.
- MSG_PEEK kernel use-after-free as patched since 14.05; its 14.04 implementation must not be treated as a 14.05 kernel route.
- BD-JB-14.00 as firmware up to 14.00 only; it is not a solution for the target firmware 14.05.

This improves confidence that separate WebKit and kernel research leads exist for 14.05, but does not establish that EVROSTAR has permission to redistribute the code or that a complete HEN payload chain is validated. The target remains PS4 Slim 14.05, and the project remains research-only.

Sources:
- https://www.psdevwiki.com/ps4/Vulnerabilities
- https://github.com/zecoxao/zecoxao.github.io/tree/main/exlpo
- https://github.com/iHaiDeeZ/1405KEX


## Update: official GoldHEN repository and 14.05 payload claim (2026-12-25)

The official public repository `GoldHEN/GoldHEN` was checked directly through GitHub:
- Its README describes GoldHEN as the HEN payload and notes that its source is currently private.
- The public Releases API currently returns v2.4b18 as the newest release entry in that repository; its published firmware list ends at 11.00.
- The repository's public CHANGELOG.md does not contain a v2.4b19.2 entry.
- A separate 2026-12-22 community report reproduces a v2.4b19.2 note saying “Added support for 14.05” but also reproduces the developer warning: “No public jailbreak at the moment.” The report is secondary evidence, not a verified official release asset or exploit-chain source.

### Engineering interpretation

Do not treat the 14.05 GoldHEN compatibility/hotfix claim as proof that an exploit exists. It is a payload-side compatibility claim. A functioning setup still needs a public, permission-cleared and reproducible userland + kernel chain, a compatible loader, and a verified payload source.

The public GoldHEN GitHub repository does not currently provide a publicly verifiable v2.4b19.2 release asset in its Releases API response. EVROSTAR will not download or rehost binaries from unofficial mirrors based only on a community post.

### Gate decision

**No change to launch readiness:** EVROSTAR HEN 14.05 remains research-only; launch stays disabled. Do not update the PS4 to chase a purported release.

Sources:
- Official GoldHEN repository: https://github.com/GoldHEN/GoldHEN
- Official public releases: https://github.com/GoldHEN/GoldHEN/releases
- Official public changelog: https://github.com/GoldHEN/GoldHEN/blob/master/CHANGELOG.md
- Secondary report reproducing the 14.05 hotfix warning (not treated as an official binary source): https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/

## Update: fresh 14.05 status cross-check (2026-12-25)

### PS4 Developer Wiki
A fresh page review now lists:
- A WebKit FontCascadeFonts use-after-free for PS4 up to 14.05, with a ShiroKlein implementation marked as working on PS4 14.05.
- A PF_ROUTE routing-socket information-leak/kernel path for PS4 up to 14.05, with a ShiroKlein implementation marked as working on PS4 14.05.
- The linked PF_ROUTE/FontCascadeFonts implementation material points into iHaiDeeZ/1405KEX, whose README identifies it as private responsible-disclosure material and says not to publish or redistribute before coordination.
- MSG_PEEK is listed as patched since PS4 14.05; the 14.04 MSG_PEEK chain is not a 14.05 solution.

These are meaningful technical research leads, but the private-disclosure restriction prevents EVROSTAR from copying, mirroring, embedding, or distributing that implementation.

### Official GoldHEN repository check
The official GitHub repository and Releases API were checked directly:
- The newest release entry returned by the official public Releases API is **v2.4b18** (published 2024-10-28).
- Its published firmware list ends at 11.00.
- The public repository metadata reports no recognized license.
- A separate secondary report dated 2026-12-22 discusses a claimed **v2.4b19.2** hotfix with a 14.05 compatibility note, but reproduces the developer warning: **“No public jailbreak at the moment.”**
- The v2.4b19.2 report is not an official release asset in the public GitHub Releases API response checked here.

Do not treat a payload-side compatibility/hotfix claim as proof that a public exploit chain is available.

### Conflicting community claims
A separate community guide updated 2026-12-24 claims PS4 14.05 can be jailbroken with GoldHEN v2.4b19.2. This conflicts with the cited hotfix warning and the absence of a corresponding official public release asset in the official Releases API response. Until an attributable, permission-cleared public source and reproducible test evidence are available, EVROSTAR will not present this claim as confirmed.

### Decision
**EVROSTAR HEN 14.05 remains research-only.** The project has not verified a permission-cleared, publicly distributable, reproducible end-to-end chain plus HEN loader for the user's PS4 Slim 14.05. No exploit or payload has been run on the user's console.

Sources checked:
- PS4 Developer Wiki vulnerabilities: https://www.psdevwiki.com/ps4/Vulnerabilities
- Private disclosure README (scope/status only; do not redistribute): https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md
- Official GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases
- Secondary v2.4b19.2 report: https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/
- Conflicting community guide: https://www.consolemodding.it/en/blogs/guide/ps5-ps4-jailbreak-firmware-list

## Correction / clarification: official GoldHEN maintainer reference to v2.4b19 (2026-12-25)

A further check of the official GoldHEN GitHub issue tracker found that maintainer SiSTR0 publicly replied on 2026-12-20 to a **PS4 13.04** plugin-manager issue: “try new GoldHEN v2.4b19 with plugin manager integrated.” The issue was closed as completed on 2026-12-22.

This means the formal public GitHub Releases page (whose latest release entry remains v2.4b18) is not the only public evidence that a v2.4b19 build exists. However, the maintainer's comment is in a 13.04 issue and does **not** establish 14.05 compatibility or provide a public 14.05 exploit chain.

A separate secondary report claims a v2.4b19.2 hotfix adds 14.05 support, while reproducing the warning that there was no public jailbreak at that time. Treat that as a payload-side claim, not proof that the browser + kernel chain is publicly available.

**Updated conclusion:** GoldHEN v2.4b19 appears to exist based on the maintainer's public comment, but no official public release asset or maintainer statement confirming a complete PS4 14.05 exploit chain was verified in this review. EVROSTAR remains research-only.

Additional primary reference:
- Official GoldHEN issue #464 (maintainer mentions v2.4b19 in a 13.04 context): https://github.com/GoldHEN/GoldHEN/issues/464
- Official GoldHEN Releases page: https://github.com/GoldHEN/GoldHEN/releases

## New community claim reviewed: mansoor0x/exlpo (2026-12-25)

A Reddit post dated 2026-12-24 claims a public PS4 14.05 WebKit jailbreak and links to:
- Host: https://mansoor0x.github.io/exlpo/
- Source repository: https://github.com/mansoor0x/exlpo

The linked page is real and displays a PS4 14.05 root/GoldHEN loader interface. Static source inspection was performed through GitHub only; the page was **not opened on a PS4 and no code was executed**.

### Repository manifest and review observations

The repository tree at the reviewed revision contains only:
- `index.html` (126,819 bytes; blob `ddf41c9b9174da702a6a89f3cb91318cb7db4a7b`)
- `goldhen.bin` (326,584 bytes; blob `959451f0a2d482d00b2ca0790a549235ea7e57a7`)
- `netlify-hud.js` (36,372 bytes; blob `2b926a4a0b1c49432cd66b73ebbd25c68a93196b`)
- `rpc_worker.js` (5,339 bytes; blob `899c7aefe4ed215106147bee0201536553008d95`)

Important findings:
1. `index.html` synchronously requests `f.ttf`, but `f.ttf` is absent from the complete repository tree. The page therefore has an unresolved required asset in the reviewed source snapshot.
2. The page automatically starts its exploit routine after load; its controls are hidden by CSS.
3. The page sends its run log to a same-origin `/result` endpoint using `navigator.sendBeacon`. This means diagnostic/exploit log content is transmitted to the host.
4. The source contains an automatic kernel/root chain and a GoldHEN binary loader. This is not a passive browser diagnostic page.
5. No README or recognized LICENSE file is present in the repository metadata/tree. No redistribution permission was established.
6. The repository is newly created (2026-12-24) and has little public history at the time of review. Community posts and a host displaying “READY” do not independently prove a successful, reproducible run on the user's PS4 Slim.

### EVROSTAR decision

**Do not open this host on the user's PS4 and do not embed, mirror, or redistribute its files.** The absent font asset, automatic exploit execution, log transmission, lack of license/permission, and lack of independent repeatable test evidence are sufficient reasons to withhold deployment.

This does not prove the author's exploit is false or malicious. It means EVROSTAR has not established the provenance, completeness, safety, permissions, or reliability needed to use it on the user's console.

### Current status

The user's PS4 Slim on 14.05 remains the confirmed test target. EVROSTAR's own page stays research-only and its launch control remains disabled. Continue source review and wait for an attributable release with a complete asset manifest, clear license/permission, privacy disclosure, and reproducible 14.05 test results.

References:
- Reddit claim (community report): https://www.reddit.com/r/ps4homebrew/comments/1ysfe7j/ps4_1405_jailbreak_released/
- Linked host (not recommended to run): https://mansoor0x.github.io/exlpo/
- Source repository (review only): https://github.com/mansoor0x/exlpo
- GoldHEN developer warning reproduced by contemporaneous report: https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/


## Source reconciliation: 14.05 public jailbreak status (2026-12-25)

The latest public references are inconsistent and must be interpreted by scope:

1. ConsoleMods' detailed Exploit Chart, edited 2026-12-24, explicitly states that no public userland exploit and no public kernel exploit exist for 14.05. This is a direct contradiction to the search snippet from its separate Getting Started page, which says an unstable WebKit implementation is available but does not name a source or full chain. The chart's detailed per-stage entry is the more precise compatibility reference. URLs:
   - https://consolemods.org/wiki/PS4:Exploit_Chart
   - https://consolemods.org/wiki/PS4:How_to_Hack_your_PS4
2. The 2026-12-22 GoldHEN v2.4b19.2 report lists 14.05 in the payload compatibility list, but also quotes the developer warning: “No public jailbreak at the moment.” GoldHEN payload compatibility is not equivalent to an available exploit chain. URL: https://www.biteyourconsole.net/2026/12/22/pubblicato-un-rapido-aggiornamento-per-goldhen-v2-4b19-2-supporto-per-la-versione-14-05-della-ps4-gia-pronto/
3. A Reddit post dated 2026-12-24 claims a public WebKit jailbreak. The linked mansoor0x/exlpo snapshot was statically reviewed and not run. It requests an absent f.ttf, auto-starts privileged exploit code, transmits logs to a same-origin endpoint, and has no recognized license/redistribution permission in the reviewed tree. Do not deploy or mirror it.
4. The iHaiDeeZ/1405KEX disclosure package states that it is private responsible-disclosure material, root-only, and excludes HEN/GoldHEN loading. It is not an authorized public HEN chain.

### Updated conclusion

There are community claims and payload-side compatibility claims, but EVROSTAR has not established a complete, public, permission-cleared, independently reproducible userland + kernel + HEN-loader chain for 14.05. The user's six browser API checks being available does not validate any exploit stage. Keep the EVROSTAR launch control disabled and continue static source review only.


## Updated technical-source review — 2026-12-25

The current PS4 Developer Wiki's detailed Vulnerabilities page now lists two relevant 14.05 leads:

- WebKit: a CSS/font-related use-after-free implementation marked working on PS4 14.05, credited to ShiroKlein, plus a shortened reimplementation linked to zecoxao. The page describes the required font asset and the bug class. Source: https://www.psdevwiki.com/ps4/Vulnerabilities
- Kernel: PF_ROUTE information leak / kernel path marked working on PS4 14.05, credited to ShiroKlein. The implementation link points to https://github.com/iHaiDeeZ/1405KEX.

Important handling restriction: fetching the iHaiDeeZ/1405KEX README through the GitHub connector confirms that it is a **private responsible-disclosure package**, explicitly says not to publish or redistribute until vendor/program coordination, and excludes HEN/GoldHEN loading (the HEN shellcode module is an inert stub). EVROSTAR must not copy, mirror, embed, or redistribute it without written permission.

The public zecoxao repository is available for static review, but public visibility alone is not a license. Its exact source revision, all dependencies/assets, and redistribution terms must be established before any reuse. The GoldHEN README documents payload features but says its source is private; a payload compatibility claim is not a full exploit chain or a loader.

This corrects the previous blanket statement that no 14.05 userland/kernel candidate was listed. There are documented technical leads, but EVROSTAR still lacks a complete, permission-cleared, reproducible chain plus a lawful HEN loader. The implementation roadmap is in `IMPLEMENTATION-ROADMAP-14.05.md`.
