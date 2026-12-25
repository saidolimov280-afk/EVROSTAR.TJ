#!/usr/bin/env node
/**
 * EVROSTAR HEN release gate (safe metadata-only check).
 * Run from the repository root: node EVROSTAR-HEN/tools/verify-release.mjs
 * This script never downloads or executes exploit/payload files.
 */
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const manifestPath = "EVROSTAR-HEN/manifest.json";
const pagePaths = ["EVROSTAR-HEN/index.html", "ps4-hen.html"];
const expectedDigest = "6dfe9fe26f5783c2f69fc30bd78ccb1628c650ee28d02eef6d8a83a9835cc2c5";

function stop(message) {
  console.error("FAIL:", message);
  process.exitCode = 1;
}

let manifestBytes;
let manifest;
try {
  manifestBytes = readFileSync(manifestPath);
  manifest = JSON.parse(manifestBytes.toString("utf8"));
} catch (error) {
  stop(`Cannot read or parse ${manifestPath}: ${error.message}`);
  process.exit();
}

const actualDigest = createHash("sha256").update(manifestBytes).digest("hex");
if (actualDigest !== expectedDigest) stop("Manifest SHA-256 differs from the pinned browser digest.");
if (manifest.schema !== "evrostar-hen-manifest/v1") stop("Unexpected manifest schema.");
if (manifest.project !== "EVROSTAR HEN") stop("Unexpected project name.");
if (manifest.release_status !== "research-only") stop("Release status must remain research-only.");
if (manifest.launch_allowed !== false) stop("Launch must remain disabled.");
if (!Array.isArray(manifest.artifacts) || manifest.artifacts.length !== 0) {
  stop("No exploit, kernel, or HEN artifacts may be approved by this research-only manifest.");
}
if (manifest.policy?.network_exfiltration !== false) stop("Manifest must explicitly prohibit diagnostic exfiltration.");

const pages = [];
for (const pagePath of pagePaths) {
  try {
    const page = readFileSync(pagePath, "utf8");
    if (!page.includes(expectedDigest)) stop(`${pagePath} does not pin the expected manifest digest.`);
    if (!page.includes("crypto.subtle.digest")) stop(`${pagePath} is missing browser SHA-256 verification.`);
    if (!page.includes("launch_allowed!==false")) stop(`${pagePath} is missing the fail-closed launch check.`);
    pages.push(page);
  } catch (error) {
    stop(`Cannot read ${pagePath}: ${error.message}`);
  }
}
if (pages.length === 2 && pages[0] !== pages[1]) {
  stop("Main and standalone pages differ; sync them before release.");
}

if (!process.exitCode) {
  console.log("PASS: manifest digest and schema verified.");
  console.log("PASS: both pages pin the same digest and use fail-closed checks.");
  console.log("PASS: no artifacts are approved; launch remains disabled.");
  console.log("NOTE: this checks repository metadata only; it does not test exploits or activate HEN.");
}
