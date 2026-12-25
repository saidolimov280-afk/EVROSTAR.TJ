import test from "node:test";
import assert from "node:assert/strict";
import { inspectChain } from "./chain-readiness.js";

test("14.05 chain is research-only and launch remains disabled", () => {
  const result = inspectChain({ consoleModel: "PS4 Slim", firmware: "14.05" });
  assert.equal(result.approvedStageCount, 0);
  assert.equal(result.launchAllowed, false);
  assert.equal(result.releaseStatus, "research-only");
  assert.deepEqual(result.stages.map((s) => s.state), ["not-integrated", "not-integrated", "not-integrated"]);
});
test("unsupported target cannot become launchable", () => {
  const result = inspectChain({ consoleModel: "PS4 Slim", firmware: "14.04" });
  assert.equal(result.launchAllowed, false);
  assert.equal(result.releaseStatus, "research-only");
});
