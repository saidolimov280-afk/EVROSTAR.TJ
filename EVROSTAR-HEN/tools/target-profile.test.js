import test from "node:test";
import assert from "node:assert/strict";
import { inspectTargetProfile } from "./target-profile.js";

test("accepts the user-confirmed PS4 Slim 14.05 as research target only", () => {
  const result = inspectTargetProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  assert.equal(result.valid, true);
  assert.equal(result.targetKey, "PS4 Slim@14.05");
  assert.equal(result.exactResearchTarget, true);
  assert.equal(result.mode, "research-only");
  assert.equal(result.launchAllowed, false);
});

test("accepts other known console families for compatibility review only", () => {
  for (const consoleModel of ["PS4 Fat", "PS4 Slim", "PS4 Pro"]) {
    const result = inspectTargetProfile({ consoleModel, firmware: "9.00" });
    assert.equal(result.valid, true);
    assert.equal(result.exactResearchTarget, false);
    assert.equal(result.launchAllowed, false);
  }
});

test("rejects unknown models and malformed or unsupported firmware strings", () => {
  assert.equal(inspectTargetProfile({ consoleModel: "PS5", firmware: "14.05" }).valid, false);
  assert.equal(inspectTargetProfile({ consoleModel: "PS4 Slim", firmware: "14.5" }).valid, false);
  assert.equal(inspectTargetProfile({ consoleModel: "PS4 Slim", firmware: "99.99" }).valid, false);
  assert.equal(inspectTargetProfile({ consoleModel: "PS4 Slim", firmware: 14.05 }).valid, false);
});

test("all outcomes keep launch disabled", () => {
  for (const profile of [
    inspectTargetProfile({ consoleModel: "PS4 Slim", firmware: "14.05" }),
    inspectTargetProfile({ consoleModel: "PS4 Slim", firmware: "14.04" }),
    inspectTargetProfile({})
  ]) assert.equal(profile.launchAllowed, false);
});
