import test from "node:test";
import assert from "node:assert/strict";
import { EvrostarAuditChain } from "./audit-chain.js";

test("audit chain appends linked events and verifies", () => {
  const chain = new EvrostarAuditChain();
  const first = chain.addEvent({ type: "project-created", project: "EVROSTAR HEN" });
  const second = chain.addEvent({ type: "diagnostic", firmware: "14.05" });
  assert.equal(first.index, 0);
  assert.equal(second.index, 1);
  assert.equal(second.previousHash, first.hash);
  assert.equal(chain.verify(), true);
});

test("invalid events are rejected", () => {
  const chain = new EvrostarAuditChain();
  assert.throws(() => chain.addEvent(null), TypeError);
});
