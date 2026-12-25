import test from "node:test";
import assert from "node:assert/strict";
import { validateProfile, evaluateReleaseGate, CORE_VERSION } from "./evrostar-core.js";

test("accepts only the declared PS4 Slim 14.05 research profile", () => {
  assert.equal(validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" }).valid, true);
  assert.equal(validateProfile({ consoleModel: "PS4 Pro", firmware: "14.05" }).valid, false);
  assert.equal(validateProfile({ consoleModel: "PS4 Slim", firmware: "14.02" }).valid, false);
});

test("release gate fails closed when stages are missing", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  const result = evaluateReleaseGate({ profile, stages: {} });
  assert.equal(result.launchAllowed, false);
  assert.equal(result.henActive, false);
  assert.deepEqual(result.missingStages, ["webkit", "kernel", "loader"]);
  assert.equal(result.releaseStatus, "research-only");
});

test("even all metadata approvals cannot claim HEN activation", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  const stages = {
    webkit: { approved: true },
    kernel: { approved: true },
    loader: { approved: true }
  };
  const result = evaluateReleaseGate({ profile, stages });
  assert.equal(result.launchAllowed, false);
  assert.equal(result.henActive, false);
  assert.equal(result.missingStages.length, 0);
});

test("exports a semantic core version", () => {
  assert.match(CORE_VERSION, /^\d+\.\d+\.\d+$/);
});
