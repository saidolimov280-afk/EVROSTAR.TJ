import test from "node:test";
import assert from "node:assert/strict";
import { inspectCandidateRegistry } from "./candidate-registry-verifier.mjs";

const base = {
  policy: {
    launch_allowed: false,
    execute_candidate: false,
    copy_or_bundle_unverified_payloads: false
  },
  candidates: [{
    id: "candidate-a",
    repository: "https://example.invalid/repo",
    pinned_revision: "a".repeat(40),
    audit_status: "static-review-only",
    decision: "Do not execute before independent verification.",
    release_manifest_eligible: false,
    findings: {
      ps4_slim_14_05_console_tested_by_evrostar: false,
      binary_and_font_provenance_verified: false
    }
  }]
};

test("accepts a research-only candidate registry", () => {
  assert.deepEqual(inspectCandidateRegistry(base), { ok: true, errors: [] });
});

test("rejects any policy that enables execution or launch", () => {
  const registry = structuredClone(base);
  registry.policy.launch_allowed = true;
  registry.policy.execute_candidate = true;
  const result = inspectCandidateRegistry(registry);
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes("launch_allowed false")));
  assert.ok(result.errors.some((e) => e.includes("execute_candidate false")));
});

test("rejects candidate marked eligible without console and provenance evidence", () => {
  const registry = structuredClone(base);
  registry.candidates[0].release_manifest_eligible = true;
  registry.candidates[0].findings.binary_and_font_provenance_verified = true;
  const result = inspectCandidateRegistry(registry);
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes("not be release-manifest eligible")));
  assert.ok(result.errors.some((e) => e.includes("provenance")));
});

test("rejects duplicate candidate identifiers", () => {
  const registry = structuredClone(base);
  registry.candidates.push({ ...registry.candidates[0] });
  const result = inspectCandidateRegistry(registry);
  assert.ok(result.errors.some((e) => e.includes("duplicate candidate id")));
});
