import test from "node:test";
import assert from "node:assert/strict";
import { inspectWebKitReadiness } from "./webkit-stage.js";

test("target PS4 14.05 reports WebKit not integrated", () => {
  assert.equal(inspectWebKitReadiness({ consoleModel: "PS4 Slim", firmware: "14.05" }).state, "not-integrated");
});
test("wrong firmware is unsupported", () => {
  assert.equal(inspectWebKitReadiness({ consoleModel: "PS4 Slim", firmware: "14.04" }).state, "unsupported");
});
test("unapproved WebKit artifact is rejected", () => {
  assert.equal(inspectWebKitReadiness({ consoleModel: "PS4 Slim", firmware: "14.05", artifact: {} }).state, "rejected");
});
