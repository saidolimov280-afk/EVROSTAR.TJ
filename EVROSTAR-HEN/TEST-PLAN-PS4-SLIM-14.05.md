# EVROSTAR HEN — PS4 Slim 14.05 test plan

Date: 2026-12-25
Target: PS4 Slim, System Software 14.05
Purpose: safe validation and evidence collection only. This is not a jailbreak installer.

## 1. Confirm the console

On the PS4, open **Settings → System → System Information** and record:
- Model: PS4 Slim (exact CUH model from the console label, if available)
- System Software: 14.05
- Internet Browser opens normally: yes/no
- Console has any unusual crashes or storage warnings: yes/no

Do not post the console serial number or account details publicly.

## 2. Preserve the test environment

- Do not update system software.
- Do not initialize the console or reinstall system software.
- Do not install unofficial PKG/FPKG files for this test.
- Do not run payloads from unknown hosts.
- If the browser or console freezes, stop testing and restart normally; do not repeat a failing exploit attempt over and over.

## 3. Current exploit status

The PS4 Dev Wiki lists:
- A WebKit FontCascadeFonts use-after-free implementation reported working on 14.05.
- A PF_ROUTE routing-socket kernel information-leak implementation reported working on 14.05.

ConsoleMods describes the 14.05 browser implementation as unstable. GoldHEN's 14.05 release note also carried an explicit warning that there was no public jailbreak at release time. Other current guides disagree. Therefore, EVROSTAR treats 14.05 as **experimental / not independently validated**, not as a confirmed stable jailbreak.

A WebKit userland exploit plus a kernel exploit is not automatically a complete, compatible chain. GoldHEN payload compatibility is a separate requirement.

## 4. Test log template

Copy and fill this only after a controlled test:

| Field | Result |
|---|---|
| Console model | PS4 Slim |
| System software | 14.05 |
| Date/time | |
| Browser opened | |
| Test page URL / source commit | |
| Browser result | |
| Console freeze / crash | |
| Kernel privilege confirmed | Not tested |
| GoldHEN payload loaded | Not tested |
| Evidence (sanitized log only) | |

Never claim “HEN active” based only on a web page message. Require console-side confirmation.

## 5. EVROSTAR release gates

- [ ] Verify the exact public source repositories and immutable commit IDs.
- [ ] Confirm licenses and redistribution permission for every dependency.
- [ ] Confirm WebKit and PF_ROUTE components are compatible on the exact 14.05 build.
- [ ] Confirm the full chain is repeatable on a PS4 Slim 14.05.
- [ ] Verify official GoldHEN payload compatibility and its integrity hash.
- [ ] Test recovery behavior and document known crash rates.
- [ ] Only then enable the launch control in EVROSTAR.

## Sources reviewed

- PS4 Dev Wiki Vulnerabilities: https://www.psdevwiki.com/ps4/Vulnerabilities
- ConsoleMods Getting Started: https://consolemods.org/wiki/PS4:Getting_Started
- GoldHEN releases: https://github.com/GoldHEN/GoldHEN/releases

**Status: test preparation only. No EVROSTAR HEN binary or confirmed installer is provided by this document.**

## User test environment confirmed (2026-12-25)

The user confirmed directly:
- Console: PS4 Slim
- System Software: 14.05
- Browser opens the EVROSTAR HEN page.
- The diagnostic action ran and displayed its result fields.
- The copy action displayed “Копирование выполнена”.
- Attempting to save the diagnostic TXT was rejected by the PS4 with “Эти данные не поддерживается системой PS4”.
- WebGL diagnostic result: “Недоступен”.
- WebAssembly (WASM) diagnostic result: “Недоступен”.
- JavaScript diagnostic result: “Работает”.
- Canvas 2D diagnostic result: “Работает”.
- Cookies diagnostic result: “Включены”.
- Online/network status diagnostic result: “Да”.

Interpretation:
- Browser diagnostics and clipboard copy are working at the UI level.
- The TXT download/save path is not usable through this PS4 flow; this does not indicate an exploit failure.
- JavaScript and Canvas 2D are available in the browser according to the user's reported diagnostics.
- Cookies are enabled and the browser reports online according to the user's diagnostic.
- The reported WebGL and WebAssembly unavailable results are diagnostic observations from the user's browser, not proof that the PS4 hardware or firmware cannot support those features in every context.
- No diagnostic values have been independently received or inspected, so individual browser capabilities must not be marked as passed beyond the user's reported observations.
- Kernel privilege and GoldHEN payload loading remain **not tested**.

Next safe step: continue with non-invasive browser checks and source/compatibility review. Do not attempt kernel exploitation or payload loading until the public source audit, license review, and full-chain compatibility checks pass.


## Display resolution reported by user (2026-12-25)

- PS4 browser diagnostic screen resolution: **1920 × 1080**.
- This is consistent with a Full HD display mode; it is a browser/display diagnostic only and does not confirm exploit compatibility or HEN activation.


## PS4-compatible report display test (2026-12-25)

- User retested the updated page and confirmed: **the report display/selection feature worked**.
- This confirms the on-page report fallback is usable on the user's PS4 browser.
- Clipboard transfer of the full report has not yet been independently confirmed in this step.
- This remains a browser UI test only; it does not test WebKit exploitation, kernel privilege, payload loading, or HEN activation.


## Clipboard copy retest (2026-12-25)

- User confirmed that copying the displayed diagnostic report from the updated PS4 browser page worked.
- The browser report display and user-confirmed copy workflow are now recorded as successful UI checks.
- These checks do not establish exploit execution, kernel privilege, payload loading, or HEN activation.


## Console identification follow-up (2026-12-25)

The user checked **Settings → System → System Information** (Russian UI equivalent) and reported these four rows:
- Name (Название): **PS4-884**
- System Software (Системное программное обеспечение): **14.05**
- IP address
- MAC address

Interpretation:
- **PS4-884 is the user-configured console name**, not the factory hardware model number.
- Firmware 14.05 is reconfirmed.
- The exact CUH model remains unknown; the user could not find a model field in that menu and reports no CUH label on the console.
- Do not ask the user to share their IP address, MAC address, serial number, or account details.
- The project can continue using the confirmed PS4 Slim / 14.05 test target; exact CUH identification is optional metadata, not a blocker for documentation and browser-level checks.

No exploit, kernel payload, or HEN activation was attempted during this identification step.

## Additional browser API checks added (2026-12-25)

The diagnostic page now reports BigInt, FontFace, document.fonts, Web Worker, DataView BigInt methods, and sendBeacon availability. These are read-only capability checks. They do not execute an exploit and do not send the report anywhere.

**Pending on-console retest:** the user should rerun the browser diagnostic and report the values for these six rows. Do not open the newly reported third-party 14.05 exploit host for this test.


## Additional browser API retest results (2026-12-25)

The user reran the six read-only API diagnostics on the target PS4 Slim / system software 14.05 and reported **“Доступен” (Available)** for every item:
- BigInt: Available.
- FontFace API: Available.
- document.fonts: Available.
- Web Worker: Available.
- DataView BigInt read/write methods: Available.
- navigator.sendBeacon: Available.

Interpretation:
- All six browser capability checks are now user-confirmed as available on this console/browser.
- This is useful compatibility evidence for evaluating browser-side requirements of the newly reported candidate.
- API presence alone does not verify that a specific exploit runs, that a kernel stage succeeds, that a loader works, or that HEN can be activated.
- The sendBeacon result confirms API availability only; EVROSTAR diagnostics do not transmit the user's report.
- No third-party exploit host was opened and no exploit or payload was executed during this test.

Next step: incorporate these observations into static compatibility research only. Keep the launch control disabled until a complete, permission-cleared, independently reproducible 14.05 chain and loader are established.


## Four additional browser API checks on the physical PS4 — 2026-12-25

The user supplied a photograph of the EVROSTAR diagnostic page displayed in the PS4 browser. The photograph shows the PS4 on-screen browser controls and the diagnostic page at the EVROSTAR HEN route. The following results are visible:

- Fetch API: **доступен** (available).
- Web Crypto SHA-256: **доступен** (available).
- URL API: **доступен** (available).
- TextDecoder: **доступен** (available).
- WebAssembly: **недоступен** (unavailable).
- WebGL: **недоступен** (unavailable).
- JavaScript: **работает** (working).
- BigInt, FontFace API, document.fonts, Web Worker, DataView BigInt, and sendBeacon: **доступен** (available).
- Browser screen resolution: **1920 × 1080**.
- Browser viewport: **1540 × 754**.
- Cookies: **включены** (enabled).
- Network status: **да** (online).

Interpretation:
- The new Fetch and Web Crypto capabilities required by EVROSTAR's manifest check are available according to the PS4 browser display.
- URL API and TextDecoder are also available.
- WebAssembly and WebGL remain unavailable in this browser context; this is recorded as a browser observation only.
- The screenshot confirms that the diagnostic page is displayed in the PS4 browser UI. It does not demonstrate exploit execution, kernel privilege, payload loading, or HEN activation.
- The manifest confirmation is a configuration/integrity check only, not a signed release or proof that an exploit binary is safe.
- No exploit or payload was executed during this test.

Next safe step: use the browser capability results to continue static source/compatibility review. Keep the launch control disabled until a complete, permission-cleared, reproducible chain and loader are established.
