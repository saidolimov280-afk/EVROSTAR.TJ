import test from "node:test";
import assert from "node:assert/strict";
import { inspectArtifacts } from "./artifact-verifier.mjs";

const base = {
  target: { console: "PS4 Slim", firmware: "14.05" },
  launch_allowed: false,
  artifacts: []
};

test("empty research manifest remains valid while launch is disabled", () => {
  assert.deepEqual(inspectArtifacts(base), { ok: true, errors: [] });
});

test("rejects enabling launch with no artifacts", () => {
  const result = inspectArtifacts({ ...base, launch_allowed: true });
  assert.equal(result.ok, false);
  assert.match(result.errors[0], /empty artifact list/);
});

test("rejects incomplete provenance and malformed digest", () => {
  const result = inspectArtifacts({
    ...base,
    artifacts: [{
      name: "candidate",
      source: "https://example.invalid/source",
      revision: "abc123",
      license: "unknown",
      sha256: "1234",
      firmware: "14.05",
      permission: "pending"
    }]
  });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes("64 hexadecimal")));
  assert.ok(result.errors.some((e) => e.includes("explicitly approved")));
});

test("rejects firmware mismatch and duplicate names", () => {
  const item = {
    name: "same",
    source: "https://example.invalid/source",
    revision: "immutable-revision",
    license: "MIT",
    sha256: "a".repeat(64),
    firmware: "14.04",
    permission: "approved"
  };
  const result = inspectArtifacts({ ...base, artifacts: [item, item] });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes("firmware")));
  assert.ok(result.errors.some((e) => e.includes("duplicate")));
});
