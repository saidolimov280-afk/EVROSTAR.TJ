# EVROSTAR GoldHEN payload assessment — 2026-12-25

## Target
- Console: PS4 Slim
- Firmware: 14.05
- Project: EVROSTAR HEN

## Official upstream check
Repository: https://github.com/GoldHEN/GoldHEN
Latest official release listed by the GitHub Releases API at review time: GoldHEN v2.4b18 (2024-10-28).
Official release notes list supported firmware:
5.05, 6.71/6.72, 9.00, 9.60, 10.00/10.01, 10.50, 10.70/10.71, 11.00.
Firmware 14.05 is not listed. Do not label the official v2.4b18 binary as compatible with 14.05.

The third-party X-F1REBALL-X/ps4-jb repository claims its own host supports firmware 14.05 and loads a separately identified GoldHEN v2.4b19.3 payload. That is a third-party integration claim, not an official GoldHEN release and not independently verified by EVROSTAR. Its README also describes separate exploit stages and model/firmware-specific caveats.

## EVROSTAR decision
- Do not rename an upstream or third-party binary and claim it is an EVROSTAR build.
- Do not patch, recompile, or redistribute GoldHEN binaries without verified source provenance, license compliance, and a reproducible build.
- Keep the EVROSTAR payload slot disabled until the exact 14.05 payload provenance, SHA-256, license, and compatibility are verified.
- A successful browser page load or exploit stage is not proof that GoldHEN loaded. Confirm on console with the GoldHEN notification/menu and Debug Settings.

## Next engineering work
1. Verify the exact 14.05 payload source and its redistribution terms.
2. Record the payload SHA-256 from a trusted release source.
3. Verify loader contract and firmware offsets against the exact payload.
4. Build a provenance/diagnostics page that reports source, version, checksum and test state without executing unverified code.
5. Test only after a complete, reviewed chain exists. Prior PS4 Slim test hung at kernel setup and did not load GoldHEN.

Status: RESEARCH ONLY — no EVROSTAR GoldHEN payload built or activated.
