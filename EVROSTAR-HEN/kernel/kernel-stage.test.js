import test from "node:test";
import assert from "node:assert/strict";
import { createKernelStage, isNonPrivilegedKernelResult, TARGET } from "./kernel-stage.js";

test("matching target fails closed without an approved component", () => {
  const result = createKernelStage({ firmware: "14.05", consoleModel: "PS4 Slim" });
  assert.equal(result.state, "not-integrated");
  assert.equal(isNonPrivilegedKernelResult(result), true);
});

test("wrong firmware is rejected before any provider can run", () => {
  const result = createKernelStage({ firmware: "14.04", consoleModel: TARGET.console });
  assert.equal(result.state, "unsupported");
});

test("unreviewed provider injection is rejected", () => {
  const result = createKernelStage({
    firmware: TARGET.firmware,
    consoleModel: TARGET.console,
    provider: () => ({ state: "loaded" })
  });
  assert.equal(result.state, "failed");
});

test("browser-facing result cannot claim privilege or activation", () => {
  const result = createKernelStage({ firmware: TARGET.firmware, consoleModel: TARGET.console });
  assert.notEqual(result.state, "loaded");
  assert.notEqual(result.state, "activated");
});
