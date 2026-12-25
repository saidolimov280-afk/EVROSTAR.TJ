import test from "node:test";
import assert from "node:assert/strict";
import { inspectLoaderReadiness, canReportHenActive } from "./loader-stage.js";

test("matching 14.05 target reports loader not integrated", () => {
  assert.equal(inspectLoaderReadiness({
    consoleModel: "PS4 Slim", firmware: "14.05"
  }).state, "not-integrated");
});

test("wrong firmware is unsupported", () => {
  assert.equal(inspectLoaderReadiness({
    consoleModel: "PS4 Slim", firmware: "14.04"
  }).state, "unsupported");
});

test("unapproved artifact is rejected", () => {
  assert.equal(inspectLoaderReadiness({
    consoleModel: "PS4 Slim", firmware: "14.05",
    artifact: { name: "unverified.bin", sha256: "unknown" }
  }).state, "rejected");
});

test("browser cannot claim HEN activation", () => {
  assert.equal(canReportHenActive({ state: "loaded" }, { state: "root" }), false);
});
