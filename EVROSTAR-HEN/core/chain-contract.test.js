import test from "node:test";
import assert from "node:assert/strict";
import { validateProfile } from "./evrostar-core.js";
import {
  CHAIN_VERSION,
  buildChainReport,
  validateStageEvidence
} from "./chain-contract.js";

const completeEvidence = {
  sourceUrl: "https://example.org/source",
  license: "Documented license",
  sha256: "a".repeat(64),
  reviewReference: "review-record-001"
};

test("chain scaffold exposes the three independent evidence stages", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  const report = buildChainReport(profile);
  assert.equal(CHAIN_VERSION, "0.1.0");
  assert.deepEqual(report.stages.map((stage) => stage.id), ["webkit", "kernel", "loader"]);
  assert.equal(report.stagesApproved, 0);
  assert.equal(report.launchAllowed, false);
  assert.equal(report.henActive, false);
});

test("provenance fields are validated but never approve a stage", () => {
  const evidence = validateStageEvidence("webkit", completeEvidence);
  assert.equal(evidence.valid, true);
  assert.equal(evidence.approved, false);
});

test("rejects unknown stages and incomplete or unsafe provenance", () => {
  assert.equal(validateStageEvidence("unknown", completeEvidence).valid, false);
  const result = validateStageEvidence("kernel", {
    ...completeEvidence,
    sourceUrl: "http://untrusted.example/source",
    sha256: "not-a-hash",
    license: ""
  });
  assert.equal(result.valid, false);
  assert.equal(result.approved, false);
  assert.ok(result.missing.includes("sourceUrl"));
  assert.ok(result.missing.includes("sha256"));
  assert.ok(result.missing.includes("license"));
});

test("even complete documentary evidence cannot activate HEN", () => {
  const profile = validateProfile({ consoleModel: "PS4 Slim", firmware: "14.05" });
  const report = buildChainReport(profile, {
    webkit: completeEvidence,
    kernel: completeEvidence,
    loader: completeEvidence
  });
  assert.equal(report.stages.every((stage) => stage.status === "review-required"), true);
  assert.equal(report.stages.every((stage) => stage.approved === false), true);
  assert.equal(report.launchAllowed, false);
  assert.equal(report.henActive, false);
});
