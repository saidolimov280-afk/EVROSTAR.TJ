import test from "node:test";
import assert from "node:assert/strict";
import {
  validateProfile,
  evaluateReleaseGate,
  CORE_VERSION,
  TARGET_MATRIX
} from "./evrostar-core.js";

test("recognizes the declared PS4 families across firmware 13.00–14.05", () => {
  for (const model of TARGET_MATRIX.consoleModels) {
    for (const firmware of ["13.00", "13.52", "14.00", "14.04", "14.05"]) {
      const profile = validateProfile({ consoleModel: model, firmware });
      assert.equal(profile.valid, true, model + " " + firmware);
      assert.equal(profile.compatibilityVerified, false);
    }
  }
});

test("marks PS4 Slim 14.05 as the primary research target, not as activated", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  assert.equal(profile.targetMatch, true);
  assert.equal(profile.researchTarget, true);
  assert.equal(profile.compatibilityVerified, false);
});

test("rejects unsupported models and firmware outside the target range", () => {
  assert.equal(validateProfile({ consoleModel: "PS5", firmware: "14.05" }).valid, false);
  assert.equal(validateProfile({ consoleModel: "PS4 Slim", firmware: "12.50" }).valid, false);
  assert.equal(validateProfile({ consoleModel: "PS4 Pro", firmware: "14.06" }).valid, false);
  assert.equal(validateProfile({ consoleModel: "PS4 Slim", firmware: "14.5" }).valid, false);
});

test("release gate fails closed when stages are missing", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  const result = evaluateReleaseGate({ profile, stages: {} });
  assert.equal(result.launchAllowed, false);
  assert.equal(result.henActive, false);
  assert.deepEqual(result.missingStages, ["webkit", "kernel", "loader"]);
  assert.equal(result.releaseStatus, "research-only");
});

test("metadata approvals cannot claim HEN activation", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  const stages = {
    webkit: { approved: true },
    kernel: { approved: true },
    loader: { approved: true }
  };
  const result = evaluateReleaseGate({ profile, stages });
  assert.equal(result.launchAllowed, false);
  assert.equal(result.henActive, false);
  assert.equal(result.compatibilityVerified, false);
  assert.equal(result.missingStages.length, 0);
});

test("exports a semantic core version", () => {
  assert.match(CORE_VERSION, /^\d+\.\d+\.\d+$/);
});
