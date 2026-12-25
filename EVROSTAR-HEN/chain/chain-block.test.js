import test from "node:test";
import assert from "node:assert/strict";
import { inspectChainBlock } from "./chain-block.js";

test("chain block links all three stages but never launches", () => {
  const result = inspectChainBlock({ consoleModel: "PS4 Slim", firmware: "14.05" });
  assert.equal(result.stages.length, 3);
  assert.equal(result.links.length, 3);
  assert.equal(result.approvedStageCount, 0);
  assert.equal(result.launchAllowed, false);
  assert.equal(result.henActive, false);
  assert.equal(result.status, "research-only");
  assert.ok(result.links.every((link) => link.state === "blocked"));
});

test("wrong target remains blocked", () => {
  const result = inspectChainBlock({ consoleModel: "PS4 Slim", firmware: "14.04" });
  assert.equal(result.launchAllowed, false);
  assert.equal(result.henActive, false);
});
